#ifndef TEXT_ENCODING_H
#define TEXT_ENCODING_H

#include "ui/gbk_font_glyphs.h"

#include <ctype.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

namespace TEXT_ENCODING
{

struct UNIT {
	uint16_t m_glyph;
	size_t m_bytes;
};

inline UNIT DecodeUnit(const char* p_text, size_t p_size, size_t p_offset)
{
	UNIT result = {0, 0};
	if (!p_text || p_offset >= p_size) {
		return result;
	}

	const unsigned char* text = (const unsigned char*) p_text;
	const unsigned char first = text[p_offset];
	if (first < 0x80) {
		result.m_glyph = first;
		result.m_bytes = 1;
		return result;
	}

	if (first >= 0x81 && first <= 0xfe && p_offset + 1 < p_size) {
		const unsigned char second = text[p_offset + 1];
		if (second >= 0x40 && second <= 0xfe && second != 0x7f) {
			const uint16_t glyph =
				GBK_FONT::kGbkToGlyph[(first - 0x81) * GBK_FONT::kTrailCount + (second - 0x40)];
			result.m_glyph = glyph ? glyph : (uint16_t) '?';
			result.m_bytes = 2;
			return result;
		}
	}

	result.m_glyph = (uint16_t) '?';
	result.m_bytes = 1;
	return result;
}

inline int LegacyLength(const char* p_text)
{
	if (!p_text) {
		return 0;
	}
	size_t size = strlen(p_text);
	size_t offset = 0;
	int count = 0;
	while (offset < size) {
		UNIT unit = DecodeUnit(p_text, size, offset);
		offset += unit.m_bytes ? unit.m_bytes : 1;
		++count;
	}
	return count;
}

inline bool LegacyGlyphAt(const char* p_text, int p_index, uint16_t* p_glyph)
{
	if (!p_text || p_index < 0 || !p_glyph) {
		return false;
	}
	size_t size = strlen(p_text);
	size_t offset = 0;
	for (int index = 0; offset < size; ++index) {
		UNIT unit = DecodeUnit(p_text, size, offset);
		if (index == p_index) {
			*p_glyph = unit.m_glyph;
			return true;
		}
		offset += unit.m_bytes ? unit.m_bytes : 1;
	}
	return false;
}

struct METRICS {
	int m_units;
	int m_columns;
	int m_rows;
};

inline METRICS Measure(const char* p_text)
{
	METRICS result = {LegacyLength(p_text), 0, 1};
	if (!p_text) {
		return result;
	}

	size_t size = strlen(p_text);
	size_t offset = 0;
	int columns = 0;
	while (offset < size) {
		UNIT unit = DecodeUnit(p_text, size, offset);
		if (unit.m_glyph == '<' && size - offset >= 6 && !strncmp(p_text + offset, "<Font=", 6)) {
			const char* close = strchr(p_text + offset + 6, '>');
			if (close) {
				offset = (size_t) (close - p_text) + 1;
				continue;
			}
		}
		if (unit.m_glyph == 27) {
			offset += unit.m_bytes;
			if (offset < size) {
				UNIT font = DecodeUnit(p_text, size, offset);
				offset += font.m_bytes ? font.m_bytes : 1;
			}
			continue;
		}
		if (unit.m_glyph == '\n') {
			if (columns > result.m_columns) {
				result.m_columns = columns;
			}
			columns = 0;
			++result.m_rows;
		}
		else if (unit.m_glyph == '\r') {
			if (columns > result.m_columns) {
				result.m_columns = columns;
			}
			columns = 0;
		}
		else if (unit.m_glyph == '\t') {
			columns += 8;
		}
		else if (unit.m_glyph >= 0x20) {
			++columns;
		}
		offset += unit.m_bytes ? unit.m_bytes : 1;
	}
	if (columns > result.m_columns) {
		result.m_columns = columns;
	}
	return result;
}

inline bool IsLegacySpaceAt(const char* p_text, int p_index)
{
	uint16_t glyph;
	return LegacyGlyphAt(p_text, p_index, &glyph) && glyph < 0x80 && isspace((int) glyph) != 0;
}

} // namespace TEXT_ENCODING

#endif
