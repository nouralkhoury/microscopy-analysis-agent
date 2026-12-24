# Microscopy Analysis Agent

Ask a question about microscopy images in plain language and get measured answers back.

> **Status:** work in progress. The features below are planned unless ticked under Progress.

## The idea

A scientist asks: *"How many nuclei are in these images?"*

The agent chooses the right analysis tool, runs it, and returns:

- the nucleus count for each image
- an image with the detected nuclei outlined
- a warning when the result may not be reliable

The language model decides which tool to use. The counting and measuring are done by image analysis code, not by the language model.

## Planned tools

| Task | Library |
| --- | --- |
| Image cleanup and measurement | scikit-image |
| Nucleus segmentation | Cellpose |
| Viewing and checking results | napari |
| Agent workflow | LangGraph |
| Testing and deployment | pytest, GitHub Actions, Docker |

## Data

Public images from the [Broad Bioimage Benchmark Collection](https://bbbc.broadinstitute.org), starting with [BBBC039](https://bbbc.broadinstitute.org/BBBC039) (fluorescence images of nuclei with labeled outlines).

Images are not stored in this repository. Download them from the source and check the usage terms there.

## Progress

- [ ] Count nuclei in one image with scikit-image
- [ ] Segment nuclei with Cellpose
- [ ] Measure errors against the labeled outlines
- [ ] Wrap the analysis as agent tools
- [ ] Add tests and automatic checks
- [ ] Package with Docker and publish a live demo

## Results

To be added once the segmentation has been measured against the labeled data.


## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/nouralkhoury/microscopy-analysis-agent.git
cd microscopy-analysis-agent
uv sync
```

Usage instructions will follow with the first working version.


## How to run

To be added with the first working version.

## Limitations

This is a learning and research project. It is not validated for diagnosis or any clinical use.
