# An inner Bellman exponential resolvent preserves the native gap

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **BER**, version 1.
Status: proved discounted value and conditional-work interface; finite
classical compensated-source trace. Independent audit requested.

The linear exponential average EGR has a full-generator source trace
but no receiving curvature term. An exponential Bellman average over
a STRICTLY INNER original-even control ball retains such a term with
its favorable sign. If its velocity smoothing age is a sufficiently
small multiple of its time scale, the new positive fields are bounded
by the ORIGINAL positive Bellman envelopes pointwise. Their two-sided
gap also contracts. The construction does not enlarge the control
radius, and the full-limit Bellman compensator must not be declared
an instantaneous classical receiving curvature without further proof.

## 1. Original envelopes and a strict discounted barrier

Use the same full natural baseline Q and the same fixed future reward
as NGB/NCG/EGR. On a deterministic prereward interval ending at T_b,
put

    H_0=F^+,  H_1=1-F^-,
    U_0=U,    U_1=1-U,
    W_i=H_i-U_i>=0,  W_0+W_1=Psi.

Thus 0<=H_i<=1, H_0+H_1=1+Psi, and U_i is baseline harmonic.
Let r>0 be the ORIGINAL NGB control radius. We use the convention

    L_b^g f=(1/2) int b(w) D_g f(w)nu(dw),
    A_g f=int |D_g f(w)|nu(dw).

The full baseline Q, including its canonical drift and every physical
mark, is retained. Only the control Hamiltonians have annular cutoffs.
For controls with |b|<=r/2, the NGB/NCG verification and cutoff passage
give the nonnegative-supermartingale inequality

    H_i(s,Z_s)+(r/4) int_t^s A_gH_i(r',Z_r')dr'        (BER1)

under the actual controlled natural continuation. It is enough here
to use the union of finite-annulus admissible predictable controls.
Their original total coefficient perturbation, not a new receiving
row comparison, is what lies inside r/2. The same statement follows
for any additionally admitted full control by its established limiting
construction; no such extension is needed to define the supremum below.

At a fixed stable velocity age 0<a<=A_* define

    S_(a,i)=P_a(gH_i)/P_a g.

SVS gives the pointwise SAME-ground estimate

    |S_(a,i)-H_i|<=C_* a A_gH_i.                     (BER2)

Here C_* depends only on the fixed upper age A_* and structural data.
Fix delta>0 and choose

    C_* a/delta<=r/8.                                (BER3)

Discounting BER1 and using BER2 proves, for every admitted inner
control b,

    E^b_[t,z][int_t^T_b delta^(-1)e^(-(s-t)/delta)
                              S_(a,i)(s,Z_s)ds
                   +e^(-(T_b-t)/delta)H_i(T_b,Z_T_b)]
       <=H_i(t,z)-(r/8)E^b_[t,z]
                     int_t^T_b e^(-(s-t)/delta)A_gH_i(s,Z_s)ds
       <=H_i(t,z).                                  (BER4)

This is a discounted Dynkin inequality for a positive supermartingale,
so it requires no time-density assertion for the rest of its increasing
compensator. The smoothing reward excess C_*a A_gH_i is paid by a
strict part of the original controlled curvature drop.

## 2. Bellman averages and contraction of the same gap

Let E_i be the supremum of the expectation on the left of BER4 over
the just specified inner controls. The forcing and terminal value are
the SAME H_i; the spatial reward and original first-source population
have not changed. Let G_i be the zero-control exponential average of
S_(a,i), with terminal H_i(T_b). Then

    0<=G_i<=E_i<=H_i<=1.                              (BER5)

EGR's signed telescope, applied to H_i and its harmonic comparison
U_i, also gives

    0<=H_i-E_i<=H_i-G_i<=C W_i,                       (BER6)
    E_[t,z] int_t^T_b (H_i-E_i)(s,Z_s)ds
                                          <=C delta W_i(t,z). (BER7)

The zero-control lower bound is sufficient for BER7; no maximizing
control is substituted into an ordinary native expectation.

The two positive forcing fields satisfy

    S_(a,0)+S_(a,1)=1+P_a(gPsi)/P_a g>=1,

and their terminal sum is >=1. Using the SAME zero control in both
problems gives G_0+G_1>=1. Combining this with BER5 proves

    1<=E_0+E_1<=1+Psi.                               (BER8)

Consequently the new pair E^+=E_0 and E^-=1-E_1 is ordered and has
gap

    0<=E^+-E^-=E_0+E_1-1<=Psi.                       (BER9)

The notation does NOT assert that these new fields bracket the
original harmonic U. Each remains dominated by the correct original
bit-error envelope. Thus every established receiving value bound
for H_i immediately applies to E_i, without an additional constant
and without a power loss in d_j.

## 3. Classical control stages and the compensated source trace

Use the finite-annulus smooth convex Hamiltonians of NGB with inner
radius r/2. Denote them by J_n. Their penalties are nonnegative and
zero at the zero control. At a fixed native stage, uniformly approximate
the continuous forcing S_(a,i) and terminal H_i by smooth bounded
functions, and solve the ordinary finite-annulus backward problem.
The same Duhamel/classical construction as NGB applies; the physical
baseline itself is never truncated. If E_(i,n) denotes these smooth
values, their exact equation is

    D_Q E_(i,n)+J_n(E_(i,n))
                       =[E_(i,n)-S_(a,i,n)]/delta.    (BER10)

The uniform forcing and terminal approximation error is denoted e_n.
Positive averaging and comparison give E_(i,n)<=H_i+e_n. The penalty
and smoothing limits recover the value supremum above, as in NGB.
At this stage, for every actual positive receiving measure mu_i
with the already established value bound

    sum_i int [H_i+S_(a,i)]dmu_i<=C_mu d_j,

the COMBINED classical generator has the literal trace

    delta sum_i int |D_QE_(i,n)+J_n(E_(i,n))|dmu_i
              <=C_mu d_j+C e_n sum_i mu_i(1).         (BER11)

The residual approximation term is removed at this fixed receiver
and fixed positive prefix. The term J_n is nonnegative and satisfies

    J_n(f)>=(r/8) int_(control annulus n)|D_gf|nu-C eps_n,

with harmless changes of the fixed constants under NGB's precise
penalty normalization. In particular, for a nonnegative receiver
test phi and an even perturbation b SUPPORTED ON THAT ANNULUS with
|b|<=r/8, the same equation yields a genuine one-sided estimate

    int phi [D_(Q+b)E_(i,n)+c r A_(g,n)E_(i,n)]dmu_i
       <=delta^(-1)int phi(H_i+e_n)dmu_i
                           +C eps_n int phi dmu_i.    (BER12)

Here c>0 is structural and may be decreased once. The negative
forcing -S_(a,i,n)/delta was discarded, not estimated with the wrong
sign. The source term on the right is paid by its ORIGINAL near-bit
value budget. A posterior-dependent phi>=0 is allowed when its
integrability is retained.

For example, on any fixed annulus one may take

    b(w)=theta [q(t,X,V,w)-q(t,X,W,w)]

with theta<=r/(16 Lambda). This is a small original-even blend at
the receiver W; both frozen rows remain exactly identified. Equation
BER12 does not authorize replacing q_W entirely by q_V. It also
does not discard the complement of the control annulus when the
full physical generator is used.

## 4. Uniform conditional future work survives

At the classical stages, integrate BER10 along the ORIGINAL baseline.
The terminal value is H_i(T_b), up to e_n. Since E_(i,n)<=H_i+e_n,

    E_[t,z] int_t^T_b J_n(E_(i,n))ds
      =E_(i,n)(t,z)-E_[t,z]H_i(T_b,Z_T_b)
                    +delta^(-1)E_[t,z]int_t^T_b(E_(i,n)-S_(a,i,n))ds
      <=W_i(t,z)+C_*(a/delta)E_[t,z]int_t^T_b A_gH_i ds
                                  +o_n(1)
      <=C W_i(t,z)+o_n(1).                           (BER13)

The last conditional curvature bound is the original upper-envelope
work estimate. For the absolute drift, BER2 and BER7 give

    E_[t,z]int_t^T_b |E_i-S_(a,i)|ds<=C delta W_i(t,z). (BER14)

Together with BER13 this bounds the classical-stage total absolute
baseline generator work by C W_i, uniformly in a,delta satisfying
BER3. The usual bounded semimartingale square calculation gives full
ordinary jump-square work bounded by C H_i. Full-mark Fatou retains
the limiting centered-curvature future potential; positive conditional
future-work transfer therefore remains available at the existing NCT
scope.

For the limiting Bellman field, however, the nonnegative Bellman
loss may initially be represented by an increasing compensator.
These arguments do not identify all of it as the pointwise density
J(E_i) at every phase. BER11--12 are asserted at the actual classical
control stages, with the stated limit order. A limit of their signed
integrated uses may retain the nonnegative compensator. This is not
a new claim of classical receiving transport or collision separately.

## 5. Relevance and precise remaining collision issue

The positive new interface is BER11--12: a paid literal compensated
generator trace with receiving curvature left on its favorable side,
together with the unchanged pointwise envelopes and gap contraction
BER5--9. It is stronger than simply taking an absolute value in EGR4.

The RFM spatial-flux problem still compares the receiver generator
at W with the original sender bridge at V. A small annular blend is
legal, but its remaining receiver row is still present. Neither the
full row replacement nor the instantaneous spatial parent/receiver
commutator follows from this note. Passing away the control annulus
also requires the actual favorable compensator in the proposed
ledger; it cannot be deleted before that passage.

The scale restriction has a genuine native interpretation. SVS gives
p_a(w)<=C a nu(w), so an added stable receiving channel of nominal
rate delta^(-1) has original-even coefficient bounded by C a/delta.
Its natural total rate includes the exact factor P_ag/g. Thus BER3
fits the same native control margin; it does not introduce a new
arbitrarily fast fixed-scale reset or a larger class of physical laws.

Exact inputs: EGR `56ddb7ee761b624b06bf5d1f059e15b685faab4e`;
NGB v2 `2c07b3240b5265ba83bfe59e03f373e114d57ef8`;
NCG `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`;
SVS `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`.
The inner Bellman exponential-resolvent proposal is due to /root.
The strict discounted barrier, gap contraction, and conditional
future-work reconstruction above were derived by /root/repo_setup.
