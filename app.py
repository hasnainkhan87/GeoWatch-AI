
import streamlit as st
import cv2
import numpy as np
import hashlib

from boundary_check import (
    create_boundary,
    draw_boundary,
    create_boundary_mask,
    check_overlap,
    calculate_overlap_percentage,
    generate_alert
)

from image_processing import (
    compute_difference,
    create_change_mask,
    clean_mask,
    filter_small_regions,
    highlight_changes
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="GeoWatch AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

ALERT_THRESHOLD = 5.0


# ==========================================
# HEADER
# ==========================================

st.title("GeoWatch AI")

st.markdown(
    "#### Environmental Intelligence & Land Monitoring"
)

st.caption(
    "Satellite-based environmental change detection "
    "and land boundary monitoring system."
)

st.divider()


# ==========================================
# SESSION STATE
# ==========================================

if "results" not in st.session_state:
    st.session_state.results = None

if "analysis_key" not in st.session_state:
    st.session_state.analysis_key = None


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Analysis Settings")

st.sidebar.caption(
    "Configure satellite images and detection parameters."
)

st.sidebar.divider()

st.sidebar.subheader("Satellite Images")

before_file = st.sidebar.file_uploader(
    "Upload Before Image",
    type=["png", "jpg", "jpeg"]
)

after_file = st.sidebar.file_uploader(
    "Upload After Image",
    type=["png", "jpg", "jpeg"]
)

st.sidebar.divider()

st.sidebar.subheader("Detection Parameters")

threshold = st.sidebar.slider(
    "Detection Threshold",
    min_value=0,
    max_value=255,
    value=80,
    help=(
        "Lower values detect smaller pixel differences. "
        "Higher values detect stronger differences."
    )
)

st.sidebar.caption(
    "Recommended starting threshold: 80"
)

run_analysis = st.sidebar.button(
    "Run Analysis",
    type="primary",
    use_container_width=True,
    disabled=(
        before_file is None or after_file is None
    )
)

st.sidebar.divider()

with st.sidebar.expander("System Information"):

    st.write("**Project:** GeoWatch AI")
    st.write("**Version:** 1.0 MVP")
    st.write("**Method:** Pixel-based change detection")
    st.write("**Boundary:** Sample polygon")
    st.write(f"**Alert Threshold:** {ALERT_THRESHOLD}%")

    st.caption(
        "Experimental environmental monitoring system."
    )


# ==========================================
# IMAGE DECODING FUNCTION
# ==========================================

def decode_image(uploaded_file):

    file_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        dtype=np.uint8
    )

    if file_bytes.size == 0:
        return None

    try:
        return cv2.imdecode(
            file_bytes,
            cv2.IMREAD_COLOR
        )

    except cv2.error:
        return None


# ==========================================
# ANALYSIS IDENTIFICATION
# ==========================================

def get_analysis_key(before_file, after_file, threshold):

    before_hash = hashlib.sha256(
        before_file.getvalue()
    ).hexdigest()

    after_hash = hashlib.sha256(
        after_file.getvalue()
    ).hexdigest()

    return before_hash, after_hash, threshold


# ==========================================
# COMPLETE ANALYSIS FUNCTION
# ==========================================

def perform_analysis(before, after, threshold):

    # Phase 3: Change detection

    difference = compute_difference(before, after)

    mask = create_change_mask(difference, threshold)

    mask = clean_mask(mask)

    mask = filter_small_regions(mask)

    highlighted = highlight_changes(after, mask)

    changed_pixels = cv2.countNonZero(mask)

    total_pixels = mask.size

    overall_percentage = (
        changed_pixels / total_pixels
    ) * 100


    # Phase 4: Boundary analysis

    polygon = create_boundary(after)

    boundary_image = draw_boundary(after, polygon)

    boundary_mask = create_boundary_mask(
        after, polygon
    )

    overlap_mask = check_overlap(
        mask, boundary_mask
    )

    overlap_highlight = highlight_changes(
        after, overlap_mask
    )

    final_image = draw_boundary(
        overlap_highlight, polygon
    )


    # Boundary statistics

    total, changed, boundary_percentage = (
        calculate_overlap_percentage(
            overlap_mask,
            boundary_mask
        )
    )

    alert = generate_alert(
        boundary_percentage,
        ALERT_THRESHOLD
    )


    # Store all analysis results

    return {
        "difference": difference,
        "mask": mask,
        "highlighted": highlighted,
        "overall_percentage": overall_percentage,

        "boundary_image": boundary_image,
        "boundary_mask": boundary_mask,
        "overlap_mask": overlap_mask,
        "final_image": final_image,

        "total": total,
        "changed": changed,
        "boundary_percentage": boundary_percentage,
        "alert": alert
    }


# ==========================================
# MAIN DASHBOARD
# ==========================================

if before_file is None or after_file is None:

    st.session_state.results = None
    st.session_state.analysis_key = None

    st.header("Welcome to GeoWatch AI")

    st.info(
        "Upload both satellite images using the "
        "sidebar to begin analysis."
    )

    st.subheader("How It Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 01")
        st.markdown("**Upload Images**")
        st.write(
            "Upload satellite images of the same "
            "location taken on different dates."
        )

    with col2:
        st.markdown("### 02")
        st.markdown("**Detect Changes**")
        st.write(
            "Compare the images to identify "
            "significant pixel-level changes."
        )

    with col3:
        st.markdown("### 03")
        st.markdown("**Monitor Boundaries**")
        st.write(
            "Identify changes within the monitored "
            "land boundary and generate alerts."
        )


else:

    before = decode_image(before_file)
    after = decode_image(after_file)

    if before is None or after is None:

        st.session_state.results = None
        st.session_state.analysis_key = None

        st.error("Invalid image file.")


    elif before.shape != after.shape:

        st.session_state.results = None
        st.session_state.analysis_key = None

        st.error(
            "Image dimensions do not match. "
            "Please upload images of the same size."
        )

        st.write("Before dimensions:", before.shape[:2])
        st.write("After dimensions:", after.shape[:2])


    else:

        # Identify current images and settings

        current_key = get_analysis_key(
            before_file,
            after_file,
            threshold
        )

        # Remove outdated results

        if st.session_state.analysis_key != current_key:

            st.session_state.results = None
            st.session_state.analysis_key = None


        # Run analysis when button is clicked

        if run_analysis:

            st.session_state.results = None
            st.session_state.analysis_key = None

            with st.spinner("Analysing satellite images..."):

                try:

                    st.session_state.results = (
                        perform_analysis(
                            before,
                            after,
                            threshold
                        )
                    )

                    st.session_state.analysis_key = (
                        current_key
                    )

                except (ValueError, cv2.error) as error:

                    st.error(f"Analysis failed: {error}")


        results = st.session_state.results


        # ==========================================
        # MONITORING OVERVIEW
        # ==========================================

        if results is not None:

            st.header("Monitoring Overview")

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Overall Change",
                    f"{results['overall_percentage']:.2f}%"
                )

            with col2:

                st.metric(
                    "Boundary Pixels",
                    f"{results['total']:,}"
                )

            with col3:

                st.metric(
                    "Changed Pixels",
                    f"{results['changed']:,}"
                )

            with col4:

                st.metric(
                    "Boundary Change",
                    f"{results['boundary_percentage']:.2f}%"
                )


            # Monitoring status

            st.subheader("Monitoring Status")

            boundary_percentage = (
                results["boundary_percentage"]
            )

            alert = results["alert"]

            st.progress(boundary_percentage / 100)

            if boundary_percentage == 0:

                st.success(alert)

            elif boundary_percentage < ALERT_THRESHOLD:

                st.warning(alert)

            else:

                st.error(alert)

            st.caption(
                "Detected changes require further verification. "
                "This analysis does not confirm illegal "
                "encroachment."
            )

            st.divider()


        else:

            st.info(
                "Both images are ready for comparison. "
                "Click Run Analysis in the sidebar."
            )


        # ==========================================
        # DASHBOARD TABS
        # ==========================================

        tab1, tab2, tab3 = st.tabs([
            "Image Comparison",
            "Change Detection",
            "Boundary Analysis"
        ])


        # ==========================================
        # TAB 1: IMAGE COMPARISON
        # ==========================================

        with tab1:

            st.header("Satellite Image Comparison")

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Before Image")

                st.image(
                    before,
                    channels="BGR",
                    use_container_width=True
                )

                st.caption(
                    f"Dimensions: {before.shape[1]} × "
                    f"{before.shape[0]} pixels"
                )

            with col2:

                st.subheader("After Image")

                st.image(
                    after,
                    channels="BGR",
                    use_container_width=True
                )

                st.caption(
                    f"Dimensions: {after.shape[1]} × "
                    f"{after.shape[0]} pixels"
                )

            st.success("Image dimensions match.")

            st.caption(
                "Images must represent the same location "
                "and be spatially aligned for reliable analysis."
            )


        # ==========================================
        # TAB 2: CHANGE DETECTION
        # ==========================================

        with tab2:

            st.header("Change Detection Results")

            if results is None:

                st.info(
                    "Run the analysis to view detected changes."
                )

            else:

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Difference Image")

                    st.image(
                        results["difference"],
                        clamp=True,
                        use_container_width=True
                    )

                    st.caption(
                        "Pixel-level differences between "
                        "the two images."
                    )

                with col2:

                    st.subheader("Change Mask")

                    st.image(
                        results["mask"],
                        clamp=True,
                        use_container_width=True
                    )

                    st.caption(
                        "White regions represent detected changes."
                    )

                st.divider()

                st.subheader("Highlighted Changes")

                st.image(
                    results["highlighted"],
                    channels="BGR",
                    use_container_width=True
                )

                st.caption(
                    "Red regions represent detected changes "
                    "across the entire satellite image."
                )


        # ==========================================
        # TAB 3: BOUNDARY ANALYSIS
        # ==========================================

        with tab3:

            st.header("Land Boundary Analysis")

            if results is None:

                st.info(
                    "Run the analysis to view boundary results."
                )

            else:

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Selected Land Boundary")

                    st.image(
                        results["boundary_image"],
                        channels="BGR",
                        use_container_width=True
                    )

                    st.caption(
                        "Blue outline represents the "
                        "sample monitored boundary."
                    )

                with col2:

                    st.subheader("Boundary Mask")

                    st.image(
                        results["boundary_mask"],
                        clamp=True,
                        use_container_width=True
                    )

                    st.caption(
                        "White pixels belong to the monitored land."
                    )

                col3, col4 = st.columns(2)

                with col3:

                    st.subheader("Overlap Mask")

                    st.image(
                        results["overlap_mask"],
                        clamp=True,
                        use_container_width=True
                    )

                    st.caption(
                        "Detected changes inside the boundary."
                    )

                with col4:

                    st.subheader("Changes Inside Boundary")

                    st.image(
                        results["final_image"],
                        channels="BGR",
                        use_container_width=True
                    )

                    st.caption(
                        "Red regions indicate detected changes "
                        "within the blue boundary."
                    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "GeoWatch AI | Environmental Monitoring System | "
    "Version 1.0 MVP"
)
