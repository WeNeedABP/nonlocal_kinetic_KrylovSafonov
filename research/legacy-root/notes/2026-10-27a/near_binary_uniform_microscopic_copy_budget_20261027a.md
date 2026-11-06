# Sharp near-binary colors have a uniform microscopic mixed-current budget

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate, author checked; independent review
requested. This result concerns the MIXED prior, whose variance may stay
of order one. It uses a near-binary label and the sharp 1+O(alpha) color
modulus, not small within-branch variance. The macroscopic mixed reveal
current is not bounded by a vanishing quantity here.

Inputs: ISS, OVP and their separately reconstructed posterior-current
estimates; NCA, `actual_near_constant_absolute_copy_budget_20261027a.md`,
`9ad3e8ca6406686e03367ddf2c7b5ca5667bca45`, for the actual finite-rectangle bookkeeping. The proof below restates the properties used, so its new
classification argument and logarithmic-horizon estimates are explicit.
Either the OSC reflected stable copy or the standard reflected free
kinetic stable copy may be used. For these copies put

    gamma=sigma/(2d+3sigma+2),      ell=log 2.

The standard-copy formulas are also recorded in the companion one-sided
copy notes. All copy parameters are fixed structural constants.

## NBM1. A mixed prior and the quantitative assertion

Fix d>=1, 0<sigma<2, D>=1 and C_0>=0. Let 0<alpha<=alpha_0 be sufficiently
small, where alpha_0<min(1,sigma/2) is fixed. Let (Z,I) have ANY joint
probability law, with Z in phase space and I in {0,1}. Neither a compact
support nor a phase density is required. Let F be a globally defined
[0,1]-valued function satisfying

    E|F(Z)-I|<=D alpha,                                  (NBM1.1)
    |F(z)-F(z')|<=exp(C_0 alpha) d_k(z,z')^alpha,
    d_k((x,v),(y,w))=|v-w|+|x-y|^(1/(1+sigma)).           (NBM1.2)

The function d_k is a metric. The prefactor exp(C_0 alpha), or an
upper bound 1+C alpha absorbed into it, is essential in the estimate
below. No small mixed variance is assumed.

Observe O_h=Z+G_h with independent copied noise. Let m_h be the old
posterior of F(Z), and write

    V=Var(F(Z)),  E(h)=Var(m_h(O_h)),
    R(h)=V-E(h)=E|F(Z)-m_h(O_h)|^2,
    e(h)=E(h/2)-E(h)>=0.

Allow the full state-dependent current channels of OVP, under their fixed
even stable upper envelope, and let B_+(h) denote their integrated
positive passive current. Then, for structural S_0>=1 and all S>=S_0,

    integral_0^(exp(-S)) B_+(h)dh
       <=C_{D,C_0} { S^(-gamma)
                       +alpha^gamma[log(e/alpha)]^(1-gamma) }.       (NBM1.3)

This is uniform over the mixed prior, its atom masses, the arrangement
of its labels, and all admissible current multipliers. In particular

    lim_(S->infinity) limsup_(alpha->0)
            integral_0^(exp(-S)) B_+(h)dh =0.            (NBM1.4)

On any finite upper horizon H, the whole positive-current integral is
bounded by C_{D,C_0,H}, uniformly as alpha tends to zero. With a fixed
compact prior the coarse OVP estimate extends that uniform bound to
all H=infinity. Neither statement says that the entire mixed budget
tends to zero.

## NBM2. Separate the near-zero and near-one sets before observing

For 0<epsilon<=1/8 define the closed sets

    A_0={z:F(z)<=epsilon},
    A_1={z:F(z)>=1-epsilon}.

If both sets are nonempty, their d_k separation is at least

    r_epsilon=[(1-2epsilon)exp(-C_0 alpha)]^(1/alpha).

This follows directly from (NBM1.2). Since
log(1-2epsilon)>=-4epsilon in the stated range,

    r_epsilon>=exp(-C_0-4epsilon/alpha).                (NBM2.1)

Classify an observed point by which of A_0,A_1 is closer in d_k,
with any fixed rule at ties. Distance to a closed set is continuous,
so the classifier is Borel. If |F(Z)-I|<=epsilon and
`d_k(G_h,0)<r_epsilon/3`, it returns I: the distance to the correct
set is below r_epsilon/3, and that to the other set exceeds
2r_epsilon/3. If one set is empty, use the other constant label;
the corresponding error is already covered by the first bad event.
Consequently the classification error is bounded by

    D alpha/epsilon + P(d_k(G_h,0)>=r_epsilon/3).       (NBM2.2)

The classifier is only a comparison estimator. It does not replace the
old posterior in any passive current.

Let j(O) be that binary classifier. Conditional-mean optimality gives

    R(h)<=E|F(Z)-j(O_h)|^2
         <=2E|F(Z)-I|^2+2P(j(O_h)!=I).

Thus, because the squared color discrepancy is at most its absolute
value, (NBM2.2) also bounds R(h), up to a structural constant.

## NBM3. A reciprocal logarithm barrier for the mixed posterior risk

Choose once a positive kappa<min(1,sigma), for example kappa=sigma/2
when that is below one, otherwise any smaller fixed value. The stable
copy has finite kappa moment in d_k and kinetic scaling

    d_k(G_h,0) =_law h^(1/sigma) d_k(G_1,0).

Markov's inequality and (NBM2.1) therefore give

    R(h)<=C D alpha/epsilon
             +C exp(kappa C_0) h^(kappa/sigma)
                                             exp(4kappa epsilon/alpha).
                                                               (NBM3.1)

This uses only a moment strictly below sigma, not a critical stable
moment or an unproved pointwise tail formula.

Put h=exp(-s), set c_*=1/(16 sigma), and choose

    epsilon=c_* alpha s,       1<=s<=s_alpha:=sigma/alpha.

Then epsilon<=1/16 and the second term in (NBM3.1) is at most
C exp(-3 kappa s/(4 sigma)). The first is C_D/s. Hence

    R(exp(-s))<=C_{D,C_0}/s,
                        1<=s<=s_alpha,                (NBM3.2)
    R(exp(-s_alpha))<=C_{D,C_0} alpha.                 (NBM3.3)

Independently, the global Holder estimator provides, for every s,

    R(exp(-s))<=C exp(-2 alpha s/sigma).               (NBM3.4)

All moment constants remain uniform for the fixed alpha_0 range.
The monotonicity of the copied channel means R(exp(-s)) is nonincreasing
in s. Combining (NBM3.3)--(NBM3.4) yields

    integral_(s_alpha)^infinity R(exp(-s))ds
                                         <=C log(e/alpha).          (NBM3.5)

To verify it directly, integrate the minimum of C alpha and
C exp(-2alpha s/sigma), splitting at their equality point. The plateau
has length at most C alpha^(-1)log(e/alpha), and height C alpha;
the exponential tail has integral at most a structural constant.

This also proves a uniform mixed trace statement: for fixed large S,
`limsup_(alpha->0) R(exp(-S))<=C/S`. In contrast, a within-branch
variance assertion alone supplies no such mixed trace rate.

## NBM4. Pay the current on dyadic blocks of logarithmic horizon

OVP's local estimate, which does not need compactness, is

    B_+(h)<=C h^(-1)R(h)^(1-gamma)e(h)^gamma.           (NBM4.1)

Write r(s)=R(exp(-s)). Then e(exp(-s))=r(s)-r(s+ell), and r is
nonincreasing. For any a<b,

    integral_a^b [r(s)-r(s+ell)]ds <=ell r(a).          (NBM4.2)

This follows by cancelling the translated intervals; it also follows
from monotonicity if b-a<ell. It is an exact single-prior telescope.

On a block a<=s<=2a lying below s_alpha, (NBM3.2), Holder's inequality,
and (NBM4.2) give

    integral_a^(2a) r(s)^(1-gamma)
                            [r(s)-r(s+ell)]^gamma ds
       <=[a r(a)]^(1-gamma)[ell r(a)]^gamma
       <=C_{D,C_0} a^(-gamma).                        (NBM4.3)

The same upper bound holds on a truncated final block ending at s_alpha.
Summing blocks with a=S,2S,4S,... costs a convergent geometric series,
C S^(-gamma). This is stronger than applying Holder once to the full
logarithmic interval; the latter would lose a growing log-log factor.

On the remaining range s>=s_alpha, (NBM4.2) and (NBM3.3) give a total
e debit at most C alpha. Combining it with (NBM3.5) and Holder gives

    integral_(s_alpha)^infinity r(s)^(1-gamma)
                             [r(s)-r(s+ell)]^gamma ds
                <=C alpha^gamma[log(e/alpha)]^(1-gamma).             (NBM4.4)

If S>s_alpha, only this last bound is needed. The substitution dh/h=-ds
in (NBM4.1) proves (NBM1.3) in all cases. For h between exp(-S_0) and a
fixed H, the bounded risks and the local current bound give a finite
structural logarithmic length. This proves the asserted uniform full
finite-horizon budget.

## NBM5. What an actual near-binary evolution additionally gives

Suppose the prior and color above vary with physical time 0<=t<=T,
with the same D,C_0 and sharp modulus, and arise from an existing whole-
space classical colored evolution as in NCA. Suppose its original
source and energy satisfy

    E integral_0^T |g(t,Z_t)|dt<=C alpha,
    E integral_0^T Gamma_K F(t,Z_t)dt<=C alpha.

The initial binary label I may be retained along this actual process;
(NBM1.1) is required uniformly in physical time. Each frozen prior
therefore obeys (NBM1.3). For the ACTUAL statement in this section, T_(q,theta) denotes the
channels of K_res=K-A|w|^(-d-sigma), with 0<A<=lambda/2, not those
of the full K. The exact standard future-copy balance gives,
for H=exp(-S), a signed residual current integral bounded in absolute
value by

    C {H+T R_bound(H)+sqrt(H T alpha)+H alpha},

where R_bound(H)<=C/S when S<=s_alpha. Indeed the two physical-time
edges have total length H and bounded integrand, the horizon edge is
the posterior risk, and the original cross/source terms have the NCA
bounds. For S>s_alpha use monotonicity and R_bound(H)<=C alpha.

Combining this signed estimate with the positive bound and
|a|=2a_+-a gives the ACTUAL uniform microscopic absolute-current limit

    lim_(S->infinity) limsup_(alpha->0)
       integral_0^T dt integral_0^(exp(-S)) dh
                    integral nu(dq)dtheta |T_(q,theta)(t,h)|=0.      (NBM5.1)

As in NCA, the absolute statement is justified first at h>=h_0>0 and
then by the uniform positive and signed bounds. This includes the
MIXED actual population and its RESIDUAL current. A channelwise absolute
bound for the full K would additionally have to pay the negative additive
baseline current; it is not asserted here. No compact prior is needed on
this finite horizon.

The theorem removes a microscopic-current and mixed-trace obstruction
for these specifically sharp near-binary families. The macroscopic
initial-label reveal current can still be order one. The earlier ARE
identity is consistent with (NBM5.1): its order-T defect may be carried
by nonmicroscopic copied horizons. There is no resulting overlap lower
bound or full target solution in this note.
