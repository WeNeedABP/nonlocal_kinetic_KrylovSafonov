# Independent audit of the true product-birth adjoint gate

Date: 2026-11-13 UTC. Reviewer: /root/native_communication.

CANDIDATE_VERSION: SBA v1,
research/2026-11-13-continuation/notes/true_product_births_and_spatial_terminal_adjoint.md,
Git blob 6dcad15d12c5a68562430bb2800546d4442d2eb5.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction.
The reviewer did not author SBA or MBA. The complete SBA blob and MBA
text were read; the source receiver algebra, two-law identity, true-exit
conventions and cutoff minorization were independently reconstructed.
This is a written audit, not formal verification.

VERDICT: NO_GAP_FOUND in SBA's stated auxiliary scope. Section 5 below
also supplies the elementary lower-bound proof left conditional in SBA15.

SCOPE_CHECKED: SBA1--17 under MBA's stated hypotheses and the additional
initial mass/compactness assumptions explicitly stated for SBA13.
NOT_CHECKED: the unrestricted target-to-CPB reduction, uniformity of an
individual cutoff in the native index, or a target resolution.

## 1. The actual product-source receiving estimate

The source J0(v,dy)=g0(v)r(y)dy is a genuine subkernel of qnew.
SBA3 bounds its even pair by the original even jump row, retaining
all receiver tails. The total source rate g0(v) is bounded.

For i in {0,1}, e_i(u)=|u-i| is affine on [0,1].
Since U is globally in that interval, the exact identity is

    e_i(U(v+w))+e_i(U(v-w))
       =2 e_i(U(v))+(1-2i)delta_w^2 U(v).

The mirrored source density is even in w. Pairing it and using
nonnegativity of e_i gives

    g0(v) int r(y)e_i(U(y))dy
      <=2g0(v)e_i(U(v))+C A_U(v).

The first term is integrable from MBA's uniform-in-time stopped
near-bit bound; the second uses MBA's actual qnew curvature budget.
This proves SBA6.

The jump compensator includes the predictable condition that the
path has not previously exited the original box. It includes a
marked jump causing the true exit and uses U at its true receiver.
For a continuous position exit there is no jump atom to add.
This agrees with SBA7, with the indicator interpreted as stated
there rather than as a post-exit cutoff suppressing the exit jump.

## 2. The spatial-terminal identity preserves both laws

U is exactly the qhat backward value of theta, not a qnew value.
For the fixed bit i, affinity on [0,1] gives

    E_qhat |theta(X_Theta)-i|
       =|E_qhat theta(X_Theta)-i|=|U(s,x,y)-i|.

Thus integrating U's paid true-birth value under the qnew source
does indeed give SBA9. The source birth measure comes from qnew;
the continuation comes from the named common qhat family.
They have not been identified.

The optional one-switch interpretation is legitimate only with a
switch flag and the stated common qhat continuation after the
chosen source. The proof needs only the explicitly defined
Campbell-weighted cohort, so no uniqueness issue concerning a
different law enters the argument.

## 3. Common-part gate and colored masses

With the exact terminal position measures mu_i of SBA10, the loss
in SBA9 is

    int theta dmu_0+int(1-theta)dmu_1.

Against any common dominating measure, for a,b>=0,

    theta a+(1-theta)b>=min(a,b).

This proves SBA12 with the full total common mass convention.

For SBA13 the kernel qhat preserves total mass, so
mu_i(R^d)=E_new[1_(I=i)int_0^(T0 cap tau_j)g0(V_s)ds].
Uniform maximal beta moments and the actual exit probability
make the discarded |V_s|>R and exited portions each smaller than
a fixed fraction of p_*. On the remaining set, g0 has a fixed
positive lower bound. The displayed color mass lower bound is
therefore valid with exactly those additional assumptions.
It proves mass, not overlap.

## 4. The no-proposal kernel domination is literal

For MBA's baseline,

    qhat=q0+(qbar-q0)1_(|w|>=rho),

the second summand is nonnegative and has total rate at most
R_rho=C rho^(-sigma). The construction uses an independent
dominating proposal clock at rate R_rho and accepts proposals
using the actual state-dependent coefficient.

If the dominating clock has no point in a time interval of length h,
the path over that interval is exactly the full additive q0-stable
kinetic path. That event is independent of the additive noise.
Thus for every nonnegative Borel terminal test,

    P_qhat(s,z;s+h,.)>=e^(-R_rho h)P_q0(h,z,.).

This proves SBA14. It does not discard large marks from the
additive stable driver; they remain part of P_q0.
It does not condition merely on no accepted proposal, whose
probability can depend on the state.

## 5. Completing the product-source lower bound in SBA15

A full phase heat-kernel lower bound is unnecessary because
the terminal observation is spatial and the birth velocity
already has the positive density r.

Let L_t be the additive q0-stable velocity noise and
J_h=int_0^h L_t dt. Conditional on birth position x and independently
sampled Y with density r, the additive terminal position is

    x+hY+J_h.

Consequently its density is exactly

    p_(h,x)(z)=h^(-d) E r((z-x-J_h)/h).                 (ASB1)

No moment of order one is used. The stable scaling of J_h, or
stochastic continuity on the compact interval [0,T2], makes
{Law(J_h):0<h<=T2} uniformly tight. Choose R_J so that

    inf_(0<h<=T2) P(|J_h|<=R_J)>=1/2.                  (ASB2)

Put h0=T1-T0>0. Fix any finite R_X. For |x|<=R_X, |z|<=1 and
h in [h0,T2], the argument of r on the event in ASB2 has norm
at most (1+R_X+R_J)/h0. Since r is positive continuous,

    inf_(|x|<=R_X, |z|<=1, h0<=h<=T2) p_(h,x)(z)
       >= (1/(2T2^d))
          inf_(|y|<=(1+R_X+R_J)/h0)r(y)=:c_ref>0.      (ASB3)

This constant depends only on the fixed data and R_X; it has no
rho or mollifier dependence.

The original compact initial support and the structural maximal
beta-moment estimates also control X_s uniformly. Indeed
X_s=X_0+int_0^s V_r dr and beta may be chosen in (0,1), so
sup_(s<=T0)|X_s|^beta <=C(|X_0|^beta+T0^beta sup_(r<=T0)|V_r|^beta).
Choose fixed R_X,R_V large enough that, for each color,

    P(I=i, s<tau_j, |X_s|<=R_X, |V_s|<=R_V)>=p_*/2      (ASB4)

uniformly for 0<=s<=T0 and all sufficiently large j.
This follows by subtracting the two moment tails and the true
exit probability from P(I=i)>=p_*.

At such a source, h=Theta-s lies in [h0,T2].
Combining ASB3 with SBA14 and then integrating the source gives,
as measures on B_1,

    mu_i(dz)>=
      [c_ref e^(-R_rho T2) T0 (inf_(|v|<=R_V)g0(v)) p_*/2] dz.
                                                               (ASB5)

Both colors therefore share the SAME positive density minorant:

    omega(mu_0,mu_1)>=
      |B_1| c_ref T0 (inf_(|v|<=R_V)g0(v)) (p_*/2)
                                      e^(-R_rho T2).             (ASB6)

This proves the claimed form c exp(-C rho^(-sigma)) in SBA15.
The baseline descendants are deliberately unstopped, as in SBA1
and SBA10; U is globally bounded and its representation includes
their full tails. The source restriction uses the qnew law's own
pre-exit record. No boundary projection or fictitious shared exit
was introduced.

## 6. Limiting order and conclusion

SBA16 is a sufficient upper estimate for the small-core replacement
error; it is not a lower bound on that error. From that estimate alone,
the individual Hessian can force rho arbitrarily small at fixed alpha.
Then ASB6 can be much smaller than the available upper bound D_U.
Even with a fixed Hessian, a positive polynomial error allowance
dominates exp(-C rho^(-sigma)) as rho tends to zero. This verifies
the stated limitation of that particular comparison.

No claim that the actual overlap vanishes follows. No claim that a
sharper overlap estimate is impossible follows. The supported result
is the exact two-law spatial-terminal source gate plus its now
fully proved, explicitly nonuniform lower minorant.

MOST_FRAGILE_STEP_RECONSTRUCTED: the product-source likelihood is
not used to transfer an occupation. Instead the paid qnew birth
value is exactly a qhat future spatial loss by binary affinity;
the separate lower bound is proved for those exact qhat descendants.

SOURCE_AND_HYPOTHESIS_CHECKS: MBA's complete text and native-law
identities were inspected. SBA's extra p_* and compact initial
support assumptions are retained. ASB1--6 are elementary calculations
derived here; no external heat-kernel theorem is invoked.

The executor was unavailable during this audit. The authoritative
review is the exact immutable Git blob uploaded through the repository
connector; no local numerical computation or formal proof assistant
run is claimed.
