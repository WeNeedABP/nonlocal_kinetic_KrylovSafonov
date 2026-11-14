# A signed fine-cost quadratic identity and the sliding age edge

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **FQI**, version 1.
Status: exact positive coupled-current identity and a complete
sliding-window test. The original RKR reaction remains OPEN.
Independent audit requested.

The literal two-cost Brier potential has a favorable complete
physical square WITHOUT a denominator Young estimate. A sliding
future logarithmic window gives the desired order-z normalization
and structural receiver separation, but introduces a real future
edge. That edge has a fixed fine-budget bound; it is not a
native-vanishing error and has no sign that can be silently dropped.

## 1. Exact coupled quadratic identity on the original natural law

Use FCF's SAME natural costs k_i, satisfying D_Q k_i=-b_i/tau,
and put

    S=k_0+k_1,  F=k_0/S,  Psi=k_0 k_1/S.              (FQI1)

The zero convention is used when S=0; on FCF's interior S>=D_N>0.
The derivatives of the homogeneous concave function Psi are

    partial_0 Psi=(1-F)^2,  partial_1 Psi=F^2.

For a receiving cost vector k' and F'=k'_0/(k'_0+k'_1), its exact
supporting-plane remainder is

    grad Psi(k).k'-Psi(k')=S'(F'-F)^2.                (FQI2)

Hence the FULL original natural generator obeys

    D_Q Psi
      =-[(1-F)^2 b_0+F^2 b_1]/tau
          -int Q(w)S(t,x,v+w)[F(t,x,v+w)-F(t,x,v)]^2 nu(dw).
                                                               (FQI3)

All physical marks, original compensations, and actual receiving
states occur in this identity. There is no covariance sign
assumption and no replacement by a Q^S native law. It follows
first at finite cutoffs and then by the established extended
generator/square passage. The nonnegative mark form may always
be retained through lower semicontinuity.

For a fixed upper prefix N, let D_N(z)=int_z^N m_s ds and
V=Psi/D_N. Then

    D_Q V
       =+[m_z/(tau D_N)]V
        -[(1-F)^2 b_0+F^2 b_1]/(tau D_N)
        -D_cost/D_N,                                 (FQI4)

where D_cost is the complete square in FQI3. This is a genuinely
signed alternative to estimating FCF's denominator commutator
absolutely. On z<=N/2, S'/D_N is uniformly positive and bounded,
so D_cost/D_N is comparable to the ORIGINAL full Gamma_Q F.

The normalized potential has original mean O(1/N), since
Psi<=k_i for either current bit. Subtracting a fixed multiple
of it from a reverse-time comparison gives favorable cost and
physical-square terms while preserving a positive coarse face
for large N. The pair separation supplied by PCL is, however,
only z/N. This identity by itself does not multiply that gain
by N/z for free: such a multiplier makes the mean correction
only O(1/z), rather than a native-vanishing coarse perturbation.

## 2. A genuine sliding future window

Now fix K>1 and, for each current z, use the future interval
[z,Kz], entirely inside the available native prefix. Set

    tau_f(z)=tau_*exp(-Kz),  t_f(t)=T-tau_f(z(t)),
    k_i^sl(t,Z)=E^Q_(t,Z)
                  int_t^(t_f(t)) b_i^T(s,Z_s)ds/(T-s),
    D_sl(z)=int_z^(Kz) m_s ds.                        (FQI5)

For the PCL separation test one may take K=3 with the original
LFB exponent 1/4. More generally the exact separation/noise
condition from PCL must be retained. No future process is
replaced by free transport.

The endpoint moves in physical time with

    t_f'(t)=K tau_f/tau.

Let e_i^T(t,Z)=P^Q_(t,t_f(t))b_i^T(t_f(t),.)(Z), with its
actual terminal cost and original continuation. The exact
moving-endpoint equation is

    D_Q k_i^sl=[-b_i^T(t,Z)+K e_i^T(t,Z)]/tau.         (FQI6)

The factor tau_f from t_f' cancels the 1/tau_f in the terminal
running cost. Thus the endpoint is of order 1/tau, not an
exponentially small source. This calculation is an ordinary
Leibniz/Markov identity at finite classical stages; for bounded
Borel costs it holds in the a.e. extended-generator sense.

The pointwise comparisons from FCF still hold:

    D_sl<=S_sl=k_0^sl+k_1^sl<=4D_sl,
    0<=S_sl-D_sl<=2k_i^sl.

Write F_sl=k_0^sl/S_sl, Psi_sl=k_0^sl k_1^sl/S_sl,
and V_sl=Psi_sl/D_sl. Since

    partial_t D_sl=[K m_(Kz)-m_z]/tau,

the complete coupled quadratic equation is

    D_Q V_sl
      =-[K m_(Kz)-m_z]/(tau D_sl) V_sl
       -L_now/(tau D_sl)+K L_edge/(tau D_sl)
       -D_cost^sl/D_sl,                              (FQI7)

where

    L_now=(1-F_sl)^2 b_0+F_sl^2 b_1,
    L_edge=(1-F_sl)^2 e_0+F_sl^2 e_1,
    D_cost^sl=int Q(w)S_sl(v+w)[Delta_w F_sl]^2 nu(dw).

Every displayed term is part of the identity. In particular the
current F_sl in L_edge is evaluated at the PARENT; it is not the
new sliding-window ratio at the future receiving state.

## 3. The sliding normalization has the coefficient-one clock

For the centered Student reference, m_z=z^(-1)int_(A tau)^infinity
(P_b k)(0)db/b. The smooth bounded k satisfies
(P_bk)(0)=1+O(b) as b decreases to zero, while its integrable
tail gives (P_bk)(0)<=C b^(-d/sigma) for large b. Therefore

    m_z=1+c_k/z+O(exp(-z)/z),
    D_sl(z)=(K-1)z+c_k log K+O(exp(-z)),
    D_sl'(z)=K-1+O(exp(-z)/z).                        (FQI8)

The harmless constants absorb fixed A and tau_*. In particular

    D_sl'/D_sl=1/z+O(1/z^2).                          (FQI9)

Thus FQI7 has precisely a negative forward coefficient-one
normalization clock, up to an integrable logarithmic remainder.
The reverse ordinary expectation has the positive corresponding
clock, with the real future edge retaining its opposite sign.

## 4. What the original fine budget actually pays

Let A_alpha(z) be FCF's horizon-averaged original cost density,
with int A_alpha dz<=C. Original positive semigroup propagation
and the bounded ground potential give

    int_J sum_i int k_i^sl dmu_i<=C int_z^(Kz) A_alpha(s)ds,
    int_J sum_i int e_i^T dmu_i<=C A_alpha(Kz).         (FQI10)

Since D_sl is comparable to z, positive Fubini gives

    int dz int_J sum_i int |F_sl-I|dmu_i
        <=C int dz z^(-1)int_z^(Kz) A_alpha(s)ds
        <=C log K int A_alpha(s)ds<=C.               (FQI11)

The common error (S_sl-D_sl)/D_sl has the same bound.
The full edge in the CRITICAL physical clock obeys

    int z [K/(tau D_sl)] sum_i int e_i^T dmu_i dt dT
          <=C int K A_alpha(Kz)dz<=C.                (FQI12)

This is a uniform FIXED budget. It is not o(1) in alpha and
cannot be reported as a native-vanishing current remainder.

The exact original-law generator and energy argument from FCF,
now including BOTH signs in FQI6, gives on finite sliding
prefixes

    int z int (|D_Q F_sl|+Gamma_Q F_sl)dmu dt dT<=C,   (FQI13)

with the actual endpoint values z int |F_sl-I|dmu retained.
Those values are bounded by C int_z^(Kz) A_alpha, hence bounded
uniformly but not uniformly small. The derivative of the weight
z contributes a favorable term when solving the forward square
identity for its nonnegative jump form. There is no factor of
1/tau in FQI13 beyond the one already in the true generator.

For the UNWEIGHTED linear sum of costs, the signed lower and
upper edges can telescope under a pure z integral by the change
of variable s=Kz. For L_now and L_edge this does not automatically
happen: their squared derivative tests use the current conditional
cost ratio. Replacing the transported old test at the future edge
by a refitted future-window ratio leaves its actual calibration
difference. No sign for that replacement is claimed here.

## 5. Application to the original RKR ledger: what is still missing

Sliding costs remove the z/N separation factor: PCL and
S_sl<=Cz give a structural lower bound for the sum of the two
opposite-bit receiver errors on a common raw focal manifold.
However the available full physical work is now the fixed
budget FQI13, rather than FCF's small O(1/N) work. The exchange
of these two scales has not produced a free signed gain.

When using FQI7 in a reverse comparison, adding V_sl adds its
positive reverse physical-square/current-cost terms and negative
future-edge term. Subtracting V_sl reverses these signs. The
coarse perturbation and the endpoint values in FQI13 are merely
bounded. A proposed cancellation with RKR10 must therefore keep
the real edge, its parent test, the actual coarse/source faces,
and the correct sign of the cost-pair square. Deleting the edge
would assert a different evolution.

The positive result is the exact coupled square FQI3/FQI7 and
the correctly paid moving edge. The remaining substantive task
is a signed pairing of that edge and square with the ORIGINAL
terminal-ground reaction, or another native comparison making
the unmatched edge error small. The presently proved bounds
alone return a finite source/work budget and do not close RKR10.

Exact dependencies: FCF `a7308ded19b71a92defa07da448a2016c910e3e8`;
PCL `220cbeaefadbd7f3d512ba72298355b5877ae06d`;
MCF `6089f1d8d659daccad4dc4132495015b6910bfac`;
RKR `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.

Provenance: the coupled Psi identity was derived here while testing
the original signed current. /root proposed the sliding [z,Kz]
window and required its moving terminal edge. The full equation,
critical normalization, and actual edge/fine-work bounds were
reconstructed here. No new target resolution is claimed.
