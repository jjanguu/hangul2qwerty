# hangul2qwerty

한글 이름을 쿼티 키보드에 대응하는 단어 리스트로 생성


## 사용법

### 기본 사용 (직접 입력)

```bash
# 이름만 입력
python3 gen.py 홍길동
# 출력: ghdrlfehd,rlfehd

# 이름과 생년월일 (MMDD)
python3 gen.py 홍길동,0305
# 출력: ghdrlfehd,rlfehd,ghdrlfehd0305,rlfehd0305

# 접미사 사용
python3 gen.py 홍길동,0305 --suffixes '123!'
# 출력: ghdrlfehd123!,rlfehd123!,ghdrlfehd0305,rlfehd0305
```

### 파일 입력

```bash
# 파일에서 여러 이름 처리
python3 gen.py -i names.txt

# 결과를 파일로 저장
python3 gen.py -i names.txt -o output.txt
```

**입력 파일 형식** (`names.txt`):
```
홍길동,0305
박민수
```

**출력 형식** (`output.txt`):
```
ghdrlfehd,rlfehd,ghdrlfehd0305,rlfehd0305
qkralstn,alstn
```

## 주의사항

이 도구로 생성된 조합은 패턴이 예측 가능하므로 실제 서비스의 비밀번호로 사용하기에는 **보안상 매우 취약**합니다. 

## 라이선스

MIT License

## 기여

이슈와 PR은 언제나 환영합니다!

---

**Made with ❤️ for Korean keyboard warriors**

