'''
Each function takes a single line and transforms it in some way.

Four functions are stubs -- they return their input unchanged and must
be implemented.  Five are already implemented and must not be touched.
'''


def _pair(line, delim, open_tag, close_tag):
    '''
    Replace each alternating pair of delim with open_tag/close_tag.

    >>> _pair('a*b*c', '*', '<i>', '</i>')
    'a<i>b</i>c'
    >>> _pair('a*b', '*', '<i>', '</i>')
    'a<i>b'
    '''
    out, i, opened = '', 0, False
    while i < len(line):
        if line[i:i + len(delim)] == delim:
            out += close_tag if opened else open_tag
            opened = not opened
            i += len(delim)
        else:
            out += line[i]
            i += 1
    return out


def _is_word(c):
    '''
    Return True if c is a word-constituent character (a-z, A-Z, 0-9, _).

    >>> _is_word('a')
    True
    >>> _is_word(' ')
    False
    >>> _is_word('0')
    True
    >>> _is_word('_')
    True
    '''
    return c != '' and (c.isalnum() or c == '_')


def _pair_word_boundary(line, delim, open_tag, close_tag):
    '''
    Replace alternating pairs of delim, but only when the delimiter
    matches at a word boundary: the preceding character is a
    non-word character (or the start of the input) AND the following
    character is a word character, when the open tag is emitted; the
    close tag is emitted when the following character is a word
    character or the end of the input.

    >>> _pair_word_boundary('This is not *italic!', '*', '<i>', '</i>')
    'This is not *italic!'
    >>> _pair_word_boundary('a *b* c', '*', '<i>', '</i>')
    'a <i>b</i> c'
    '''
    out, i, opened = '', 0, False
    marks = []
    while i < len(line):
        if line[i:i + len(delim)] == delim:
            prev = line[i - 1] if i > 0 else ''
            nxt = line[i + len(delim)] if i + len(delim) < len(line) else ''
            if opened:
                if not _is_word(nxt):
                    marks.append(('close', i))
                    i += len(delim)
                    continue
            else:
                if (not _is_word(prev)) and nxt and not nxt.isspace():
                    marks.append(('open', i))
                    i += len(delim)
                    continue
        out += line[i]
        i += 1
    for pos in range(0, len(marks) - 1, 2):
        out = out[:marks[pos][1]] + open_tag + \
            out[marks[pos][1]:marks[pos + 1][1]] + close_tag + \
            out[marks[pos + 1][1]:]
    return out


def compile_headers(line):
    i = 0
    while i < len(line) and line[i] == '#':
        i += 1
    if i == 0 or i > 6:
        return line
    rest = line[i:]
    if rest and not rest[0] == ' ':
        return line
    content = rest.strip()
    if not content:
        return line
    return f'<h{i}> {content}' + '</h' + str(i) + '>'


def compile_italic_star(line):
    return _pair_word_boundary(line, '*', '<i>', '</i>')


def compile_italic_underscore(line):
    return _pair(line, '_', '<i>', '</i>')


def compile_strikethrough(line):
    return _pair(line, '~~', '<ins>', '</ins>')


def compile_bold_stars(line):
    return line


def compile_bold_underscore(line):
    return _pair(line, '__', '<b>', '</b>')


def compile_code_inline(line):
    out, inside, i = '', False, 0
    while i < len(line):
        if line[i:i + 3] == '```':
            out += '```'
            i += 3
            continue
        c = line[i]
        if c == '`':
            out += '</code>' if inside else '<code>'
            inside = not inside
        elif inside and c == '<':
            out += '&lt;'
        elif inside and c == '>':
            out += '&gt;'
        else:
            out += c
        i += 1
    return out


def compile_links(line):
    out = line
    while '[' in out and '](' in out:
        i = out.find('[')
        j = out.find('](', i)
        k = out.find(')', j)
        if j < 0 or k < 0:
            break
        out = out[:i] + f'<a href="{out[j+2:k]}">{out[i+1:j]}</a>' + out[k+1:]
    return out


def compile_images(line):
    return line
