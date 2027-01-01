# Project Instructions

Use with the [EPIC Workflows](https://professional-analytics.github.io/epic/).

## Topic

Foundations for streaming data projects.

This project introduces the basic project structure used throughout the course.

The example project:

- reads sales records from a local CSV file
- processes each record one at a time
- writes consumed records to a local output CSV file
- logs each step of the workflow

## Example Files

Review these files before making your changes:

| File                             | Purpose                            |
| -------------------------------- | ---------------------------------- |
| `src/streaming/consumer.py` | Reads and processes local messages |
| `src/streaming/core/utils.py`    | Provides shared project helpers    |
| `data/sales.csv`                 | Provides example input records     |

The example data starts in:

```text
data/sales.csv
```

NOTE: Consumers handle analytics, so our work focuses on them.
Producers can typically be used and copied with
few changes (just authorship) throughout the course,
unless you decide you want to work with a custom dataset
(which is always optional, and never required).

## Explore the Example Project

Read the project and run it before making any changes.
Look at the terminal output, the files in **data/output/**, and **project.log**.
These results are your baseline for comparison.

## Perform a First Technical Modification

Make a small technical change that does not break the script.
Choose any one of these (or a different modification as you like):

- Edit `.env` and change the number of messages created to 6-10 or more.

Be very careful when making changes.
Confirm the script still runs successfully after your change.

## Implement a Custom Project (Using These Techniques)

Copy the consumer file:

```text
src/streaming/consumer.py
```

Rename your copy:

```text
src/streaming/consumer_yourname.py
```

Use your name or any professional alias, in lowercase with underscores.
For full credit, include it in the name of each code file you create.

Then:

- Add the command you use to run your file to the README.md
- Share your observations about this example project.

## Key Skill Focus

As you work, focus on:

- the way streaming producers and consumers act independently
- how might a small business owner need more computers as business grows
- how can we keep important messages from "getting lost"
  hint: explore "replication"

Your goal is to make small changes and keep the project running.

## Communicate Results Professionally

Make sure the title and narrative reflect your work.
Verify key files:

- README.md
- docs/ (source and hosted on GitHub Pages)
- src/ (your renamed script)

Ensure your project clearly demonstrates:

- successful script execution
- output in the project.log
- newly streamed data file in `data/output`
