# quant-agent

ML 시그널과 LLM 판단을 결합한 작은 퀀트 트레이딩 에이전트. 퀀트를 직접 만들며 배우려는 목적의 학습용 프로젝트다.

## 역할 분담

ML은 가격과 피처에서 정량적 엣지를 뽑아 상승 확률 같은 숫자 시그널을 낸다. 빠르고 싸서 백테스트에서 매 봉마다 돌릴 수 있다. LLM은 그 시그널과 시장 맥락을 받아 게이트 역할을 한다. 따를 만한 시그널인지 판단하고 사람이 읽을 근거를 단다. LLM이 ML을 무작정 뒤집지는 않게 설계한다.

백테스트는 비용과 lookahead 문제 때문에 ML 시그널과 룰로만 돌린다. LLM은 실시간 단건 의사결정과 설명에만 붙인다.

## 로드맵

- Phase 0: 골격 + 성과지표(누적수익률, 샤프) — 지금 단계
- Phase 1: 데이터 → 피처 → ML 시그널 → 최소 백테스트 루프 → 지표 리포트
- Phase 2: LLM 의사결정·설명 계층
- Phase 3: 실시간 피드 + 모의거래(testnet)
- Phase 4: 실거래 (선택, 실제 손실 위험)

언어는 학습 자료가 압도적으로 많은 Python으로 시작한다. 전략에 확신이 서면 ML 모델만 ONNX로 내보내 C#/.NET 백엔드에서 실행할 수 있다.

## 실행

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

## 주의

학습용 코드이고 투자 조언이 아니다. Phase 4는 실제 돈이 걸린다.
