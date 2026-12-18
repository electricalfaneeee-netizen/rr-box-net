# rrBoxNet

A PyTorch-based framework that combines a traditional trading technique with deep reinforcement learning. After creating and overlaying boundaries, the model evaluates path-based chances of crossing specific boundaries.

```mermaid
flowchart LR
  subgraph Data
    A[Fetch Price Data] --> B[Live FracDiff]
  end
  subgraph BoxModel ["Box Model"]
    B --> C[Risk-reward box creation]
  end
  BoxModel --- BoxModelOutput
  subgraph BoxModelOutput ["Box Model Output: [ATR mult, 1:x R:R, candle length]"]
    direction LR
    SL["ATR Multiplier<br/>(Stop-Loss Distance)"]
    TP["1:x R:R (output x)<br/>(Take-Profit Target)"]
    Hold["Candle Length<br/>(Max Trade Duration)"]
  end
  subgraph PredictionModel ["Prediction Model"]
    B --> E[Inference]
    C --> E
  end
  subgraph PredictionModelOutput ["Prediction Model Output (softmax)"]
    direction LR
    P["Profit probability"]
    L["Loss probability"]
    TO["Timeout probability"]
  end
  PredictionModel --- PredictionModelOutput
  E --> F[Action]
```
