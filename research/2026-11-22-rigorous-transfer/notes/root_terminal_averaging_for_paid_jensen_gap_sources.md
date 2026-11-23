# Terminal averaging pays the actual Jensen-gap source measure

Date: 22 November 2026. Author: `/root`.
Identifier: **TAC35**. Status: proved conditional integration criterion;
the required relative current for the Jensen gap is not established.

## 1. One history and a family of observers

Fix 0<T_0<T_1 inside a common source-valid physical time interval.
Use ONE conservative DCC law mu_t and its original global capped
fields on [0,T_1]. Normalize its mass to one for convenience. Let
U_c(t)=int(u_0^c+u_1^c)dmu_t, c>=2 fixed. MPB35, exact
`4e437d99318afbef62b53d73116b5ac553331a01`, independently audited
at `315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326`, gives

    0<=U_c<=1,  U_c(0)>=1-epsilon_0,
    (dU_c)_+([0,T_1])<=epsilon_0+c C T_1/H.          (T1)

For every terminal parameter T in [T_0,T_1], choose its own common
Gaussian observer at time t<T, on this SAME history. It may be a
deterministic kinetic Gaussian or the independent capped CFC future
covariance. Define the MPB gap

    Z_T(t)=sum_i int (K_T mu_t)^(1-p_T(t))
                          (K_T(u_i^(c/p_T(t))mu_t))^p_T(t)-U_c(t).
                                                               (T2)

For a revealed random covariance the integral is additionally averaged
over that independent observer, as in MPB/CFC. In either case Z_T>=0.
The exponent c remains fixed. Thus U_c does not depend on T, on the
observer, or on p_T. Decreasing p_T has the favorable exact PNS KL
term and introduces no hidden derivative in U_c.

Take p_T(0)=p_0>0 and coarse covariance families uniformly positive
and bounded for T in [T_0,T_1]. Native zero births and compact normalized
anchors then give a positive coarse lower bound

                            Z_T(0)>=z_*>0                     (T3)

after choosing the classical stage sufficiently large. The constant
is independent of H and the classical stage. For a revealed CFC
observer, one may restrict to a fixed positive-probability range of
rescaled covariances to obtain the same lower bound, retaining its
actual probability. No claim is made for a coarse covariance that
degenerates with an unrecorded parameter.

## 2. The precise unproved current premise

Suppose that the COMPLETE current, including all original field
receivers and the actual covariance-copy derivative, can be bounded
so that for every T in this range

    dZ_T(t)>=-gamma Z_T(t)/(T-t) dt-nu(dt),
    0<=gamma<1,                                     (T4)

on every closed terminal band. Here the nonnegative CALENDAR measure
nu is independent of the chosen terminal observer, and satisfies

    nu([0,T_1])<=epsilon_0+3c C T_1/H.              (T5)

The MPB scalar source and its true baseline supply exactly the valid
choice

    nu(dt)=(2c C/H)dt+(dU_c)_+(dt).                 (T6)

Thus T5 is already paid once the rest of the current has the stated
relative form. T4 itself remains an extra mathematical premise. A
bound proportional to N_T=Z_T+U_c is not T4.

The exponent may vary with T and t if it is bounded above by the
same gamma<1, because Z_T>=0 permits the displayed weaker bound.
The coefficient gamma need not tend to zero with H; it must remain
strictly below one. The positivity of this gap is essential to that
observation.

## 3. The actual fine face is sufficient

At each fixed classical stage MPB's Gaussian-noise argument gives

    Z_T(t)<=C_stage k_T(t)^2 E_observer||Gamma_T(t)||,
    k_T=c/p_T.

For the deterministic kinetic observer or the CFC capped observer,
the last covariance moment is at most C(T-t)^(2/sigma). If k_T
grows at most logarithmically to a fixed power, it follows that

               Z_T(t)=o((T-t)^gamma) as t increases to T,       (T7)

because gamma<1<2/sigma. The stage-dependent Lipschitz constant is
held fixed before this terminal limit. The estimate requires no
uniform separation of support sets and no lower bound on u_i.

For example p_T(t)=p_0/[1+log(T/(T-t))]^r is compatible with T7
for every fixed r>0. This example only states the fine-face and
parameter-derivative legality; it does not prove T4 for that schedule.

## 4. Integrate at a terminal time with finite weighted debit

Multiplying T4 by (T-t)^(-gamma) on a closed band gives

    (T-t)^(-gamma)Z_T(t)
       >=T^(-gamma)Z_T(0)
                       -int_[0,t](T-s)^(-gamma)nu(ds).

At each T for which the weighted integral is finite, T7 and monotone
convergence imply

    Z_T(0)<=T^gamma int_[0,T)(T-s)^(-gamma)nu(ds).                (T8)

Any atoms at terminal points concern a Lebesgue-null set of T. They
are not silently charged a bounded test. The terminal integral is
shown finite at almost every T by the next calculation, rather than
being assumed finite for each terminal time.

Tonelli applied to the NONNEGATIVE measure nu gives

    int_(T_0)^(T_1) int_[0,T)(T-s)^(-gamma)nu(ds)dT
      =int_[0,T_1) int_(max(T_0,s))^(T_1)
                                      (T-s)^(-gamma)dT nu(ds)
      <= T_1^(1-gamma)/(1-gamma) nu([0,T_1]).       (T9)

This is finite precisely in the stated exponent range. Averaging
T8, using T3 and T9, proves the explicit necessary bound

    z_* <= T_1/[(1-gamma)(T_1-T_0)]
                                   [epsilon_0+3c C T_1/H].     (T10)

Choose H large and then the native classical stage with epsilon_0
small. T10 is impossible. Thus T4, if proved with its exact native
history and uniform coefficient, closes this route to the original
sharp-family contradiction.

## 5. Scope and the remaining obligation

The operation proved here is terminal averaging on one fixed physical
law. It does not refit the law, receiver values or baseline after
choosing a favorable terminal time. It pays an actual finite source
measure, including a possibly sharply concentrated baseline variation.

For gamma>=1, the integral in T9 can diverge even for a bounded
nonzero density near the terminal diagonal. Total variation alone
therefore does not justify that stronger range. A separate local
time estimate or cancellation would be needed.

Likewise, static Fisher/native-KL inequalities are not a replacement
for T4: NFK/BIF/DSK record relevant countertests. RFC/CFC's passive
clock concerns a different complete current. The outstanding task is
a relative current/copy estimate for the ACTUAL corrected gap Z_T,
with coefficient below one and the genuine debits T6. This note
discharges only the subsequent singular-source integration and
terminal-time selection, not that load-bearing current estimate.
