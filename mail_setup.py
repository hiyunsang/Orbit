# -*- coding: utf-8 -*-
"""
mail_setup.py — 네이버 메일 연결 (DESIGN §64.1). 메일_연결.bat 이 부른다.

아이디와 비밀번호를 이 창에서 받아(비밀번호는 화면에 안 보임) imap.naver.com 에 실제로 로그인해 보고,
되면 Windows 자격 증명 관리자에만 둔다. 파일 · 로그 어디에도 적지 않는다.
  python mail_setup.py           연결(다시 하면 바꾸기)
  python mail_setup.py --remove  끊기
"""
import getpass
import imaplib
import sys

import mail


def main(argv):
    if "--remove" in argv:
        print("메일 연결을 끊었어요." if mail.delete_cred() else "연결된 메일이 없어요.")
        return 0
    print("Orbit — 네이버 메일 연결")
    print("먼저 네이버 메일 → 환경설정 → POP3/IMAP 설정에서 'IMAP/SMTP 사용' 을 '사용함' 으로 해 두세요.")
    print("2단계 인증을 쓰면 네이버 내정보 → 보안설정 → 애플리케이션 비밀번호를 하나 만들어 그것을 넣으세요.\n")
    cur = mail.read_cred()
    if cur:
        print("지금 연결된 아이디: %s (새로 넣으면 바뀝니다)\n" % cur[0])
    user = input("네이버 아이디: ").strip()
    if user.endswith("@naver.com"):
        user = user[:-len("@naver.com")]
    if not user:
        print("아이디가 비어 있어 그만둡니다.")
        return 1
    pw = getpass.getpass("비밀번호(입력해도 화면에 안 보입니다): ")
    if not pw:
        print("비밀번호가 비어 있어 그만둡니다.")
        return 1
    print("\n네이버에 로그인해 보는 중…")
    try:
        m = mail.connect(user, pw)
        m.select(mail.BOX, readonly=True)
        m.logout()
    except imaplib.IMAP4.error:
        print("로그인이 거절됐어요. IMAP 사용 설정과 비밀번호(2단계 인증이면 애플리케이션 비밀번호)를 확인해 주세요.")
        return 2
    except OSError as e:
        print("네이버 메일 서버에 닿지 못했어요: %s" % e)
        return 3
    mail.write_cred(user, pw)
    print("연결됐어요. Orbit 이 10분마다 새 메일을 읽어 할 일 · 일정에 넣습니다(메일함은 읽음 표시도 바꾸지 않아요).")
    print("Orbit 설정 화면의 '메일 지금 확인' 으로 바로 받아 볼 수 있어요.")
    return 0


if __name__ == "__main__":
    code = main(sys.argv[1:])
    try:
        input("\n엔터를 누르면 닫힙니다.")
    except EOFError:
        pass
    sys.exit(code)
