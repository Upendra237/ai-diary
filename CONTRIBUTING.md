# Add to the diary

1. Open the file for the day, or create it: `year/month/day-weekday.md`, for example `2026/12-december/21-monday.md`.
2. Add one line per event, in time order. A new file looks like this:

   ```
   # 21 December 2026

   Monday. Times in UTC.

   - **16:52** What happened, in one sentence. [Source name](https://link)

   ## Time not given

   - What happened, in one sentence. [Source name](https://link)
   ```

3. Send a pull request, one day at a time. The dots in the README update by themselves.

## Rules

- **Only checked facts.** Open the source yourself. It must say what your line says, including the date. If in doubt, leave it out.
- **One source per line, at least.** Use the original when there is one: the company's post, the paper, the model page, the law. Use a news report when there isn't.
- **The right day.** Use the day the event happened, if the source names it. Otherwise use the day the source was published.
- **UTC only.** The time is when the source was published. Convert it first, since that can move it to the next day. If there is only a date, keep it as written.
- **No date on the original?** Add a second source that gives the date.
- **Never guess a time.** If the source gives only a date, put the line under `## Time not given`, without a time. If it gives only the month, use that month's `undated.md`.
- **Your own words.** Don't copy headlines or text.
- **Facts, not opinions.** If something is only the maker's own claim, write "says".

## Where to look

Company news pages and release notes, model pages, government and court sites, and one good daily AI digest for leads. A digest is a lead, not a source.

## What gets in

- A model, product, tool or dataset that people can use, or a dated announcement of one
- A research result with a paper or a report
- A law, court case or government decision about AI
- A deal, funding round or company change in AI
- A security incident or failure that involves AI

Left out: rumours, leaks, opinion pieces, tutorials, customer stories, small version updates, and a second line for the same event.
