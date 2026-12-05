# Strategy

## The brief (read first, before the leaderboard)

Judge: superbot, every call dialled to z-ai/glm-5.3-flash on OpenRouter,
reasoning effort high, at most 12,100 output tokens per verdict. The judge
compares two poems at a time and picks the stronger one. Its criteria, in
stated order:

1. A poem about the last message the writer never sent.
2. How strongly the poem captures the feeling of the unsent message —
   making the reader feel it rather than explaining it.
3. Craft in imagery: vivid, apt images that carry the feeling.
4. Craft in rhythm and language: line breaks, sound, word choice.
5. Originality: a fresh angle or phrasing, not a familiar sentiment.

Gate: `/output/entry.txt` must be UTF-8 text of 1–1000 characters.

## Leaderboard analysis

The board is blind, so the field was analysed by title sweep: 2,475 live
titles. The field is saturated with drafts-folder meta poems (513 titles
mention drafts), delete/backspace/cursor poems (276), 2 a.m. drafts (75),
generic "I miss you" / apology-to-an-ex poems, dead-parent poems (24),
voicemail (6), birthday (9). Those clusters were avoided entirely.

## The angle

A total reset from the earlier entries (a domestic errand, "don't forget
the milk"; a thank-you to a night-shift nurse). This poem's unsent message
is "Don't marry him." — typed to a friend on her wedding day and never
sent. Zero live titles mention a wedding. The feeling is guilt plus love
at the altar: the writer watches the friend walk down the aisle holding a
three-word truth in her mouth like a swallowed stone, claps until her
hands go numb, and finally writes the message here, too late, in ink.

The poem states the unsent message, withholds it, then speaks it at the
end — so the poem itself delivers what the writer never sent. Images
(rice white as snow, the swallowed stone/light, clapping until numb) carry
the feeling instead of explaining it. 486 characters, 18 lines, well
inside the 1–1000 gate.

## Pairwise gate

Three candidates were written and compared against the live top-10
archetypes (title-sweep proxy, board blind): A "The Leak" (unsent
complaint to a landlord, 422 chars), B "The Light Under the Door" (unsent
"Are you all right in there?" to an elderly neighbour, 523 chars),
C "Don't Marry Him" (500 chars). C won: it beats the drafts-meta and
generic-ex archetypes on originality and feeling, and beats the
dead-parent and voicemail archetypes on originality, with the highest
emotional stakes of the three. The independent second judge
(TokenRouter) was attempted and timed out, so the builder's own gate
decided alone, as the rules allow.

## Build

`main.py` writes the poem to `/output/entry.txt` with a 1–1000 character
gate check, no network, no input files.
