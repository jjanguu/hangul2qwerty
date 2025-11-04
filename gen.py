#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import re
import sys
from typing import List, Optional, Tuple


# 한글 음절 유니코드 범위
HANGUL_BASE = 0xAC00
HANGUL_END = 0xD7A3

# 초성, 중성, 종성 개수
CHOSUNG_COUNT = 19
JUNGSUNG_COUNT = 21
JONGSUNG_COUNT = 28

# 초성 리스트
CHOSUNG_LIST = [
    'ㄱ', 'ㄲ', 'ㄴ', 'ㄷ', 'ㄸ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅃ',
    'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅉ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'
]

# 중성 리스트
JUNGSUNG_LIST = [
    'ㅏ', 'ㅐ', 'ㅑ', 'ㅒ', 'ㅓ', 'ㅔ', 'ㅕ', 'ㅖ', 'ㅗ', 'ㅘ',
    'ㅙ', 'ㅚ', 'ㅛ', 'ㅜ', 'ㅝ', 'ㅞ', 'ㅟ', 'ㅠ', 'ㅡ', 'ㅢ', 'ㅣ'
]

# 종성 리스트
JONGSUNG_LIST = [
    '', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ',
    'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ',
    'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'
]

# 두벌식 키보드 매핑
CHOSUNG_QWERTY = {
    'ㄱ': 'r', 'ㄲ': 'R', 'ㄴ': 's', 'ㄷ': 'e', 'ㄸ': 'E',
    'ㄹ': 'f', 'ㅁ': 'a', 'ㅂ': 'q', 'ㅃ': 'Q', 'ㅅ': 't',
    'ㅆ': 'T', 'ㅇ': 'd', 'ㅈ': 'w', 'ㅉ': 'W', 'ㅊ': 'c',
    'ㅋ': 'z', 'ㅌ': 'x', 'ㅍ': 'v', 'ㅎ': 'g'
}

JUNGSUNG_QWERTY = {
    'ㅏ': 'k', 'ㅐ': 'o', 'ㅑ': 'i', 'ㅒ': 'O', 'ㅓ': 'j',
    'ㅔ': 'p', 'ㅕ': 'u', 'ㅖ': 'P', 'ㅗ': 'h', 'ㅘ': 'hk',
    'ㅙ': 'ho', 'ㅚ': 'hl', 'ㅛ': 'y', 'ㅜ': 'n', 'ㅝ': 'nj',
    'ㅞ': 'np', 'ㅟ': 'nl', 'ㅠ': 'b', 'ㅡ': 'm', 'ㅢ': 'ml', 'ㅣ': 'l'
}

JONGSUNG_QWERTY = {
    '': '', 'ㄱ': 'r', 'ㄲ': 'R', 'ㄳ': 'rt', 'ㄴ': 's', 'ㄵ': 'sw',
    'ㄶ': 'sg', 'ㄷ': 'e', 'ㄹ': 'f', 'ㄺ': 'fr', 'ㄻ': 'fa',
    'ㄼ': 'fq', 'ㄽ': 'ft', 'ㄾ': 'fx', 'ㄿ': 'fv', 'ㅀ': 'fg',
    'ㅁ': 'a', 'ㅂ': 'q', 'ㅄ': 'qt', 'ㅅ': 't', 'ㅆ': 'T',
    'ㅇ': 'd', 'ㅈ': 'w', 'ㅊ': 'c', 'ㅋ': 'z', 'ㅌ': 'x',
    'ㅍ': 'v', 'ㅎ': 'g'
}


def decompose_hangul(char: str) -> Optional[Tuple[str, str, str]]:
    """한글 음절을 초성, 중성, 종성으로 분해"""
    code = ord(char)
    if code < HANGUL_BASE or code > HANGUL_END:
        return None
    
    code -= HANGUL_BASE
    chosung_idx = code // (JUNGSUNG_COUNT * JONGSUNG_COUNT)
    jungsung_idx = (code % (JUNGSUNG_COUNT * JONGSUNG_COUNT)) // JONGSUNG_COUNT
    jongsung_idx = code % JONGSUNG_COUNT
    
    return (
        CHOSUNG_LIST[chosung_idx],
        JUNGSUNG_LIST[jungsung_idx],
        JONGSUNG_LIST[jongsung_idx]
    )


def hangul_to_qwerty(name: str) -> List[str]:
    """한글 이름을 두벌식 키보드 영문으로 변환 (음절 단위 리스트 반환)"""
    result = []
    for char in name:
        parts = decompose_hangul(char)
        if parts:
            cho, jung, jong = parts
            qwerty = CHOSUNG_QWERTY[cho] + JUNGSUNG_QWERTY[jung] + JONGSUNG_QWERTY[jong]
            result.append(qwerty)
    return result


def normalize_mmdd(date_str: str) -> Optional[str]:
    """다양한 날짜 형식을 MMDD 4자리로 정규화"""
    digits = re.findall(r'\d+', date_str)
    
    if not digits:
        return None
    
    if len(digits) == 1:
        num_str = digits[0]
        length = len(num_str)
        
        if length == 8:  # YYYYMMDD
            mmdd = num_str[4:8]
        elif length == 4:  # MMDD
            mmdd = num_str
        elif length == 3:  # MDD
            mmdd = '0' + num_str
        else:
            return None
    else:
        month = int(digits[0])
        day = int(digits[1])
        mmdd = f"{month:02d}{day:02d}"
    
    try:
        mm = int(mmdd[:2])
        dd = int(mmdd[2:4])
        if not (1 <= mm <= 12 and 1 <= dd <= 31):
            return None
    except:
        return None
    
    return mmdd


def generate_candidates(name: str, mmdd: Optional[str], suffixes: List[str]) -> List[str]:
    """이름과 날짜로부터 계정 이름 후보 생성"""
    qwerty_syllables = hangul_to_qwerty(name)
    if not qwerty_syllables:
        return []
    
    # 기본 base 생성
    full = ''.join(qwerty_syllables)
    tail = ''.join(qwerty_syllables[1:]) if len(qwerty_syllables) > 1 else ''
    
    # base 리스트 (중복 제거)
    bases = [full]
    if tail and tail != full:
        bases.append(tail)
    
    candidates = []
    
    # 접미사가 있으면 접미사 조합 생성
    if suffixes:
        for base in bases:
            for suffix in suffixes:
                candidates.append(base + suffix)
        # MMDD가 있으면 MMDD 조합도 추가
        if mmdd:
            for base in bases:
                candidates.append(base + mmdd)
    else:
        # 접미사가 없으면 base + MMDD 조합
        for base in bases:
            candidates.append(base)
            if mmdd:
                candidates.append(base + mmdd)
    
    return candidates


def process_input_file(input_path: str, suffixes: List[str]) -> List[str]:
    """입력 파일을 처리하여 결과 리스트 반환 (각 이름당 한 줄)"""
    all_results = []
    processed = 0
    skipped = 0
    
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            
            if not line:
                continue
            
            # 콤마로 분리
            if ',' in line:
                parts = line.split(',', 1)
                name = parts[0].strip()
                date_str = parts[1].strip()
                
                if not name:
                    skipped += 1
                    continue
                
                mmdd = normalize_mmdd(date_str) if date_str else None
            else:
                name = line.strip()
                mmdd = None
            
            if not name:
                skipped += 1
                continue
            
            candidates = generate_candidates(name, mmdd, suffixes)
            if candidates:
                # 콤마로 구분하여 한 줄로
                all_results.append(','.join(candidates))
            processed += 1
    
    print(f"처리 완료: {processed}개 항목 처리, {skipped}개 항목 건너뜀", file=sys.stderr)
    
    return all_results


def write_output(output_path: Optional[str], results: List[str]):
    """결과를 파일 또는 표준 출력으로 저장"""
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            for item in results:
                f.write(item + '\n')
        print(f"결과를 {output_path}에 저장했습니다.", file=sys.stderr)
    else:
        for item in results:
            print(item)


def process_single_name(name: str, suffixes: List[str]) -> List[str]:
    """단일 이름을 처리하여 결과 리스트 반환"""
    # 콤마로 분리 (이름,MMDD 형식 가능)
    if ',' in name:
        parts = name.split(',', 1)
        name = parts[0].strip()
        date_str = parts[1].strip()
        mmdd = normalize_mmdd(date_str) if date_str else None
    else:
        mmdd = None
    
    candidates = generate_candidates(name, mmdd, suffixes)
    if candidates:
        return [','.join(candidates)]
    return []


def main():
    parser = argparse.ArgumentParser(
        description='한국어 이름을 두벌식 키보드로 변환하여 계정 이름 후보 생성'
    )
    parser.add_argument('name', nargs='?', help='변환할 이름 (또는 -i/--input 사용)')
    parser.add_argument('-i', '--input', help='입력 텍스트 파일 경로')
    parser.add_argument('--suffixes', default='', help='접미사 문자열')
    parser.add_argument('-o', '--output', help='출력 파일 경로 (지정하지 않으면 표준 출력)')
    
    args = parser.parse_args()
    
    # name과 input 둘 다 없으면 에러
    if not args.name and not args.input:
        parser.error('이름 또는 --input 파일을 지정해야 합니다.')
    
    # 접미사 파싱 (문자열 그대로 사용)
    suffixes = [args.suffixes] if args.suffixes else []
    
    try:
        if args.input:
            # 파일에서 읽기
            results = process_input_file(args.input, suffixes)
        else:
            # 직접 입력받은 이름 처리
            results = process_single_name(args.name, suffixes)
    except FileNotFoundError:
        print(f"오류: 입력 파일 '{args.input}'을 찾을 수 없습니다.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"오류: {e}", file=sys.stderr)
        sys.exit(1)
    
    try:
        write_output(args.output, results)
    except Exception as e:
        print(f"오류: 출력 실패 - {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
