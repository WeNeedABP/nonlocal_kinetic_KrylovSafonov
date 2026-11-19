# An actual stable-source family makes rare receiver height and lag cost sharp

Date: 2026-11-19 UTC. Author: `/root/receiving`.
Identifier: **ARH32**, version 1.
Status: written actual-law auxiliary counterexample; independent audit
requested. It is NOT a complementary native family and NOT a counterexample
to the target Holder estimate.

The abstract source hypotheses in SRS32/PRM/CCR do not imply that a rare
remote record has only logarithmic normalized original height. The
polynomial height is attained on a constant-coefficient stable process,
with a uniform full-source and full-paired-curvature bound. Moreover,
every joining of the prescribed genuine records has lag comparable to
the inverse remote speed. The genuine synchronization from SRS32 retains
the polynomial height. Thus optimizing the time joining alone cannot
close that family. Extra complementary/native information is essential.

## 1. A fixed structural tuple and a smooth source family

Work in d=1 and fix 0<sigma<2. Let the velocity process be the symmetric
stable Levy process with generator

    L f(v)=PV integral [f(v+w)-f(v)]|w|^(-1-sigma)dw
          =(1/2)integral delta_w^2 f(v)|w|^(-1-sigma)dw. (ARH1)

The coefficient row is identically one, for EVERY member of the family.
Position follows X'=V. Thus the same original coefficient, all marks,
all-birth realization and actual future law are fixed throughout.

Choose a smooth function 0<=phi<=1 supported in (1/4,3), with
phi=1 on [1/2,5/2]. One explicit choice is

    phi(z)=chi(4z-1)chi(6-2z),
    chi(t)=a(t)/(a(t)+a(1-t)),
    a(t)=exp(-1/t) for t>0, and a(t)=0 for t<=0.

For C>=1 define the nonnegative bounded classical potential

    H_C(t,x,v)=C^sigma phi(v/C).                       (ARH2)

Its global supremum is C^sigma; each member is bounded, but this
supremum is NOT uniform in C. The source field is independent of
physical time and position.

Let

    K_phi=sup_z integral |delta_w^2 phi(z)| |w|^(-1-sigma)dw<infinity.

This is finite by the uniform quadratic Taylor bound at small w and
boundedness of phi at large w. The change of variables w=Cz gives
the exact identities

    A_(H_C)(v)=A_phi(v/C)<=K_phi,
    L H_C(v)=L phi(v/C).                               (ARH3)

Thus the ENTIRE paired-curvature function and generator are bounded
independently of C, including the remote receiver tail. For any
fixed c_A>0 put A=(1/2+c_A)K_phi. Since L H_C<=A_(H_C)/2,

    (T+L)H_C<=A-c_A A_(H_C)                            (ARH4)

globally. Both A and c_A are fixed as C varies. Every bounded honest
stop therefore satisfies the ordinary full-source ledger with the
literal terminal H_C and its full nonnegative curvature reserve.

There is also a ZERO-running-source version. On any fixed strip
0<=t<=T, replace H_C by

    Htilde_C(t,x,v)=H_C(v)+A(T-t).

It is nonnegative and has exactly the same velocity curvature,
while (T+L)Htilde_C<=-c_A A_(H_C). Its entrance height at a bounded
sender is the fixed AT. Every remote receiver is still at least
C^sigma. This variant shows that the obstruction below persists
with a nonnegative source supermartingale and a bounded ENTRANCE
budget, even when the running source is zero. The deterministic
time correction is paid at entrance, as in NUI's barrier ledger.

## 2. Two actual first-record laws

Fix R>0. Start the two actual constant-row kinetic processes from

    (X_0^0,V_0^0)=(-R,0),    (X_0^1,V_0^1)=(R,0).

They carry indices 0 and 1 only as immutable labels. Both potentials
are the SAME H_C. No complementary field identity is imposed.

Choose a fixed stage length h>0 and a prequiet bound M such that
the standard stable maximal estimate gives the quiet probability
needed in DRS, and such that

    hM<R/2.                                            (ARH5)

For example take M=(4 C_max h)^(1/sigma) and then choose h small
enough. These parameters depend on the fixed row/order and R, not C.
Take C sufficiently large for the DRS first-record construction,
including C>=4M and C>=4R/h+2M, and C>4M.

On the predictable prequiet gate, before its first selected mark,
reserve the actual landing channel

    j(c)dc dt=b_tag c^(-1-sigma)1_(C<=c<=2C)dc dt,
    b_tag=2^(-1-sigma).                                (ARH6)

It is a subchannel of the true constant-row Levy marks at every
eligible sender. The accepted label is

    beta=X_T-Tc.

The scalar DRS theorem, as restated and independently audited in
PRM31 v2, supplies the common retained label measure

    eta(d beta,dc)=(3 b_tag/8)c^(-2-sigma)
       1_(C<=c<=2C)1_(-R-hc/2<=beta<=-R)d beta dc,

    m_C=eta(1)=k_* h C^(-sigma),
    k_*=(3 b_tag/16)(1-2^(-sigma))/sigma>0.             (ARH7)

All records are real receiving jumps, with their original times.
The retention coin uses only the observed record and is at most one.
The full source is global, so there is no unpriced source exit.

At every eligible source |V|<=M<C/4, H_C(V)=0. At EVERY selected
receiver c in [C,2C], however,

    H_C(T,X_T,c)=C^sigma.                               (ARH8)

Consequently each retained record marginal Pi_i satisfies EXACTLY

    integral H_C dPi_i=m_C C^sigma=k_* h,
    (1/m_C)integral H_C dPi_i=C^sigma.                  (ARH9)

The source budget at entrance is zero plus Ah, independent of C.
Thus its normalized bound B/m_C has the same C^sigma growth as
the actual receiver height. ANY nonzero further retention inside
this channel still has normalized height exactly C^sigma. No
height-dependent coin within the channel can improve it.

In particular a uniform logarithmic receiver estimate of the form
normalized height <=K(1+log C), based solely on the fixed source,
curvature and row constants above, is false.

## 3. No conditional-time joining makes the physical lag smaller in order

Before the actual first tag, each prequiet history satisfies

    |X_T^i-X_0^i|<=hM.

For ANY joining of the two retained record laws over their equal
label (beta,c),

    c(T_1-T_0)=X_(T_1)^1-X_(T_0)^0.

The right side lies in [2R-2hM,2R+2hM]. Thus every paired record
has T_1>T_0 and

    (R-hM)/C <= Delta:=T_1-T_0 <=(2R+2hM)/C.           (ARH10)

This holds for an arbitrary conditional joining of times over the
common label, not only the conditionally independent joining.
Further retention preserves it. Both bounds are strictly positive
and structural multiples of C^(-1).

Hence the complete receiving height plus the characteristic
logarithmic lag cost obeys

    (1/m_C)integral [H_C(z_0)+H_C(z_1)+(1/sigma)log Delta] dpi
       >=2 C^sigma-(1/sigma)log C+(1/sigma)log(R-hM).
                                                               (ARH11)

It diverges to positive infinity. This is an ACTUAL joint-cost
lower bound for this source family; it is not merely the failure
of a sufficient Markov estimate.

## 4. Genuine common-time continuation preserves the obstruction

Apply SRS32 with the original constant-row all-birth family.
The common physical time is S=T_1. Only the earlier receiver
continues, for the already known duration Delta. Its receiving
velocity begins at c in [C,2C]. The plateau of H_C extends from
C/2 to 5C/2, so every such c has distance at least C/2 from the
plateau boundary.

The stable maximal estimate, conditional on the full joined
receipt packet before its new independent future is sampled,
gives

    P(sup_(u<=Delta)|V_(T_0+u)-c|>C/2 | packet)
                              <=K Delta C^(-sigma).

Therefore

    E[H_C(S,Z_0)|packet]>=C^sigma-K Delta,
    H_C(S,Z_1)=C^sigma.                                (ARH12)

In particular the normalized total synchronized height is at least
2C^sigma-K/C. The source upper bound SRS3 remains valid and uniform
before normalization. There is no contradiction between the two:
m_C itself has order C^(-sigma).

The matched labels also imply x_0+cDelta=x_1. Write L_u for the
fresh original stable velocity fluctuation and N_u=integral_0^u L_r dr.
The exact synchronized phase difference is (N_Delta,L_Delta), up
to signs. With the same-time kinetic gauge

    D=|L_Delta|+|N_Delta|^(1/(1+sigma)),

stable scaling gives, conditional on the packet,

    D law=Delta^(1/sigma) Z,
    Z=|L_1|+|N_1|^(1/(1+sigma)).                        (ARH13)

Here Z has a fixed distribution independent of C and of the joined
record. Its absolute logarithm is integrable. Positive logarithms
follow from any p moment with 0<p<sigma. For negative logarithms,
the joint law (N_1,L_1) has bounded density: its Fourier exponent
is a positive constant times integral_0^1 |eta+u xi|^sigma du,
which is bounded below by c|(xi,eta)|^sigma by compactness of
the unit circle. Fourier inversion therefore gives a bounded
density. It follows that

    P(Z<epsilon)<=K epsilon^(2+sigma),  0<epsilon<=1,

which is integrable in the negative-log layer-cake formula.
Thus ARH10 and ARH13 imply, uniformly over all the record joinings,

    (1/m_C)integral E log D dpi
                            =-(1/sigma)log C+O(1).     (ARH14)

Combining ARH12--14, the actual synchronized joint functional
mean(total original height + log distance) tends to positive
infinity. The mean of D^p similarly has order C^(-p/sigma), so
the moment certificate in SRS15 has the same logarithmic gain,
with an actually polynomial height debit.

## 5. The precise boundary and the surviving research question

This is a constant-kernel, smooth, globally source-valid family
with real first records, full original receiving curvature, true
source formulas, arbitrary retained common-label joinings, and
honest receiving-born continuations. It demonstrates that the
rare-record factor can be genuinely necessary at the abstract
source level, even after temporal synchronization and optimization
of the conditional receipt-time pairing.

It deliberately lacks the complementary normalized native fields
and exact unit sharp modulus of the original research reduction.
The potentials also have growing sup norm as C increases; their
support in velocity moves outward. No violation of the saved
classical interior Holder estimate follows, and no fixed-tuple
all-exponent target counterexample is asserted.

For the zero-source variant in Section 1, all receiving-height
lower bounds survive with only bounded deterministic additions.
The synchronized total height still grows like 2C^sigma, whereas
the genuine logarithmic-distance gain is only of order log C.

Accordingly, a successful improvement of SRS/PRM/CCR must use
additional NATIVE information that excludes this calibration,
or a different communication event than the prescribed remote
one-shell channel. It cannot be deduced only from the abstract
nonnegative source, full-curvature reserve, bounded entrance
height, or the freedom to rejoin the existing receipt times.

The next test is the joint receiving-cost functional with the
exact complementary sharp fields inserted, retaining both their
original off-contact equations. The present calibration identifies
the information that such a proof must actually use.

## Frozen dependencies

The DRS input used here is the version restated in PRM31 v2,
`../../2026-11-18-late-continuation/notes/communication_compatible_center_first_record_budget.md`,
blob `ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f`, with audit
`../../2026-11-18-late-continuation/audits/alternative_audit_compatible_center_first_record_budget.md`,
blob `f85a51d6bfe06043752de1e05247df7a4b3e0a47`.
The time geometry and source continuation are proved directly
above. SRS32's corresponding full conditional construction is
`receiving_source_paid_common_time_packets.md`, frozen at
`1964af5881b58a91fe8b37b799a36e3e7034216a`.
