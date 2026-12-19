# 영상 프롬프트 틀

빈칸: `{{childLook}}` 아이 캐릭터 시트 묘사, `{{outfit}}` 의상, `{{opponent}}` 상대 괴수 또는 마법 친구, `{{scene}}` 레퍼런스 장면 묘사, `{{story}}` 스토리에서 고른 디테일 1~2개.

```text
Vertical 9:16 live-action fantasy film, 35mm, natural film grain, no glossy CGI look.
{{scene}}
The hero is {{childLook}}, wearing {{outfit}}. Keep the child's face clearly visible in at least half the shots, three-quarter or front view.
{{opponent}} appears and the child faces it; heavy, real weight in every movement.
Include: {{story}}.
One continuous scene, slow deliberate camera, no text on screen.
```

규칙
- 아이 얼굴이 보이는 컷을 절반 이상(뒷모습만 나오는 영상은 불만 1순위).
- 다른 회사 캐릭터·의상 이름은 쓰지 않는다(`findBannedTerms`로 확인).
- 초안 480p `draft: true` → 손님 OK 후 `draft_job_id`로 1080p.
