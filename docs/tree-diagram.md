graph TD
    START(Start) --> A1_Q1{Axis 1: Agency}
    A1_Q1 -- Choice --> A1_Q2
    A1_Q2 -- Choice --> A1_R1[Reflection]
    A1_R1 --> BRIDGE_1(Bridge to Axis 2)
    BRIDGE_1 --> A2_Q1{Axis 2: Contribution}
    A2_Q1 -- Choice --> A2_Q2
    A2_Q2 -- Choice --> A2_R1[Reflection]
    A2_R1 --> BRIDGE_2(Bridge to Axis 3)
    BRIDGE_2 --> A3_Q1{Axis 3: Radius}
    A3_Q1 -- Choice --> A3_Q2
    A3_Q2 -- Choice --> SUMMARY[Summary Node]
    SUMMARY --> END(End Session)