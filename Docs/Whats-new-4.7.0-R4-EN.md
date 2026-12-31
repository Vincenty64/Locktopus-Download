# New in Locktopus Morph X 4.7.0 R4

[Locktopus](../README.en.md) · [Polski](Nowosci-4.7.0-R4-PL.md)

Choose **Tools → Password generator → Exclude similar characters**. Filtering is off by default. Basic excludes `0Oo1Il|`. Extended also excludes `2Zz5Ss8B6G9gq`. Alternatively, select any of the 19 groups or enter a custom list. Select **Apply**. Selecting all groups excludes every digit.

## How to tell O from zero

Revealed passwords use black letters, red digits and blue symbols. A monospaced font helps distinguish an uppercase I from a lowercase l.

### Choose a filter in the generator

Select “Exclude similar characters”. Start with Basic. For more control, choose from 19 groups or type a custom list. The application remembers the selection on this device.

### Check the remaining choices

The filter limits the alphabet for random passwords. It skips whole words in phrases and whole syllables in MorphSyllable. It also works with custom dictionaries. Letter case matters.

### If generation fails

Check separators and suffixes. Excluding every digit conflicts with adding four digits to a story. Allow some digits or turn off the suffix.

**Colours help when typing. Copying gives you plain text. Changing the filter draws a new result and leaves stored passwords unchanged.**

## How filters affect the result

Excluding characters can make passwords easier to type, but it narrows the available pool. Check the remaining characters or words and the bit count after changing a filter.

### Random passwords

For independent uniform draws, multiply the length by log₂ of the alphabet size. If 32 characters remain, each position contributes 5 bits. A 24-character password then has 120 bits.

### Dictionary phrases

With 256 distinct words after filtering, each random selection contributes 8 bits. Ten independent selections give 80 bits. A fixed separator adds no randomness.

### Stories and syllables

MorphPhrase accounts for available sentence patterns and words. MorphSyllable considers alternative ways to split a result into syllables. To increase the bit count, increase the length or draw more elements.

**The bit count describes the generation model. Shannon entropy per character describes the character distribution in a text. They measure different things.**

