# Degrounded native Fokker--Planck comparison and the exact posterior refit

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **DPR**, version 1.
Status: exact same-law identities and regularized entropy bounds;
independent audit requested. The QSD adjoint gate remains open.

This note makes the uncolored QSD occupation into a finite measure for
the ORIGINAL even generator, without assuming a density. A convolution
in free-transport coordinates produces an exact smooth forward equation
with a posterior row between the original ellipticity constants. The
shifted comparison has its own shifted source and posterior prior.
Those priors differ in the row tested by QSD. No Markov projection,
translation-entropy premise, or native spatial trace is inserted.

## 1. The complete occupation and its inverse-ground mass

Keep QSD1--18, GSL's literal later-reset sources, and its positive clock.
The source-descendant occupation, before restricting r<=T, is

    Omega_r=sum_i int_(s<=r) exp(C0(r-s))
                         B_i(ds,dz) P^Q_(s,r)(z,dz'),
    B_i(ds,dx,dv)=kappa 1_(I_src)(s) ds
                              mu_i^X(s,dx) eta(v)dv,
    eta(v)=r_0(v)g(v)/a_0,      r_0=r,
    Q=q(r,x,v,w)g(v+w)/g(v).                         (DPR1)

The source spatial marginal is the ACTUAL NATURAL parent marginal.
It is not replaced by the spatial marginal of an original-law parent.
All first births preceded I_src; all later physical paths and marks
after each counted source are retained.

Define the positive measure

    m_r(dz)=g(v)^(-1)Omega_r(dz).                    (DPR2)

This measure has a structural finite mass, despite the fact that a
generic natural moment statement need not include the power 1/g.
Indeed, from any fixed product receiver law eta at (s,x), NLA7 gives

    E_eta^g [1/g(V_r)]
      =a_0^(-1) E_(r_0)^original
                        exp[-int_s^r (L_qg/g)(u,Z_u)du]
      <=a_0^(-1) exp(C(r-s)).                       (DPR3)

The identity follows first for the increasing truncations of 1/g,
then by monotone convergence. Its right side is finite because
|L_qg/g|<=C for every original even bounded row. The same identity
holds conditionally at each actual later product source, with its
actual source position. Integrating its structural source intensity
and bounded clock proves sup_r m_r(1)<=C.

The transformed source is exactly

    Bhat(ds,dx,dv)=g(v)^(-1)sum_i B_i
      =(kappa/a_0)1_(I_src)(s)ds
                       [sum_i mu_i^X(s,dx)] r_0(v)dv.           (DPR4)

This is a finite measure. No higher unweighted natural velocity moment
and no conditional-density premise is used.

For every smooth compact test, the exact forward equation is

    partial_r m + div_x(v m)
       = L_q^*m + c m + Bhat,
    c=C0-V_q^g,       V_q^g=L_qg/g,       |c|<=C.     (DPR5)

To verify the conjugation, test Omega's natural forward equation with
phi/g. The kinetic derivative of g is zero, and

    L_q^g(phi/g)=g^(-1)L_q phi
                                  -(phi/g)(L_qg/g).

The conditional ground identity supplies the finite integrability
needed to extend this weak computation. DPR5 is an unnormalized
dual rewriting of the same actual occupation; it does not substitute
another path law for any QSD observation.

## 2. A constant shear in free coordinates, including its source

Fix QSD's anchor T and set y=(a,v)=(x-rv,v). Write qbar_r(y,w) for
q(r,a+rv,v,w), and similarly for the bounded reaction. A physical
mark w translates y by

    ell_r w=(-r w,w).

The kinetic transport is removed. The original full paired generator
on free coordinates is

    L_(a,r)phi(y)
       =(1/2)int a(r,y,w)
             [phi(y+ell_r w)+phi(y-ell_r w)-2phi(y)]nu(dw).
                                                               (DPR6)

The original increment-evenness of a, not source/receiver symmetry,
justifies this formula. All physical marks are present.

The Galilean shear becomes the CONSTANT translation

    S_e y=y+E,             E=(-T e,e).               (DPR7)

Let n_e=(S_-e)_#m. Thus, if m had a density, n_e(y)=m(y+E).
It satisfies exactly

    partial_r n_e
      =L_(qbar_e,r)^* n_e+c_e n_e+Bhat_e,
    qbar_e(r,y,w)=qbar(r,y+E,w),
    c_e(r,y)=c(r,y+E),
    Bhat_e=(S_-e)_#Bhat.                             (DPR8)

In physical coordinates c_e=C0-L_(q_e)g_e/g_e, with g_e(v)=g(v+e).
Both complete sources DPR4 and DPR8 are part of the comparison.
There is no replacement of Bhat_e by Bhat.

## 3. Exact positive convolution and the posterior row

Let N=2d. Choose M>N and the probability density

    k_epsilon(y)=C_(N,M) epsilon^(-N)
                     (1+|y|^2/epsilon^2)^(-M/2).

It satisfies, for every fixed derivative order k,

    |D^k k_epsilon|<=C_k epsilon^(-k) k_epsilon.

Let m_epsilon=k_epsilon*m and n_(e,epsilon)=k_epsilon*n_e.
Convolution commutes with the constant shear and with every mark
translation ell_r w. Therefore n_(e,epsilon)(y)=m_epsilon(y+E).

Whenever m_r is nonzero, m_epsilon is strictly positive. Define

    a_epsilon(r,y,w)
      = int k_epsilon(y-z)qbar(r,z,w)m_r(dz)
                                           /m_epsilon(r,y),
    c_epsilon(r,y)
      = int k_epsilon(y-z)c(r,z)m_r(dz)
                                           /m_epsilon(r,y).     (DPR9)

Then the exact regularized forward equation is

    partial_r m_epsilon
       =L_(a_epsilon,r)^*m_epsilon
                    +c_epsilon m_epsilon+Bhat_epsilon.         (DPR10)

The row is original-even and

    lambda<=a_epsilon<=Lambda,
    |D_y^k a_epsilon|<=C_k Lambda epsilon^(-k),
    |c_epsilon|<=C.

These are conditional averages under the ORIGINAL measure m_r,
not derivatives of q. The bounds follow from the relative derivative
bounds of k_epsilon and differentiation of the positive quotient.

For n_(e,epsilon), the posterior row is EXACTLY

    b_(e,epsilon)(r,y,w)=a_epsilon(r,y+E,w),           (DPR11)

with reaction c_epsilon(r,y+E) and source
Bhat_epsilon(r,y+E). This follows by changing the latent variable
under the shifted measure n_e. Its posterior prior is n_e, not m.

These equations hold in the full weak sense and, at positive mass,
as L1-valued equations in time. For example the L1 norm of the
paired small-mark contribution is bounded by
C epsilon^(-2) m_r(1) int_(|w|<=1)|w|^2 nu(dw); the large-mark
contribution is bounded by C m_r(1). The source has finite time mass.
This is sufficient for the entropy calculation below on any fixed
positive-epsilon interval. No classical existence theorem for a
new projected process is needed or claimed.

## 4. Honest regularized translation entropy and source terms

The elementary Student translation bound gives, for any y and E,

    (1+|E|/epsilon)^(-M)
      <=m_epsilon(y)/m_epsilon(y+E)
      <=(1+|E|/epsilon)^M.                           (DPR12)

It holds for EVERY finite positive original measure, including a
singular one, because the pointwise kernel comparison may be
integrated against that same measure.

For finite densities p,q define the unnormalized relative entropy

    H(p|q)=int [p log(p/q)-p+q].

The translated densities have equal mass, so DPR12 gives

    0<=H(m_epsilon|n_(e,epsilon))
      <=M m_r(1) log(1+|E|/epsilon).                 (DPR13)

The identical bound holds for the two smoothed sources, with their
actual source mass in place of m_r(1). If the source is zero both
source densities and their entropy are zero. Neither claim assumes
finite translation entropy before convolution.

For precision, fix e and epsilon, abbreviate m=m_epsilon, n=n_epsilon,
a=a_epsilon, b=b_epsilon, R=m/n, and
r_w(y)=R(y+ell_r w)/R(y). At positive times of nonzero mass the exact
entropy derivative is

    d/dr H(m|n)
      = int m int [a log r_w+b(1-r_w)]nu(dw)
        +int [c m log R+d n(1-R)]
        +int [B0 log R+B1(1-R)].                    (DPR14)

The mark integral is paired in w. Equivalently, with
Psi(u)=u-1-log u>=0, its collision part is

    -D_epsilon+K_epsilon,

    D_epsilon=int m int a Psi(r_w)nu(dw)>=0,
    K_epsilon=int m int (a-b)(r_w-1)nu(dw).          (DPR15)

D_epsilon is an ordinary nonnegative full-mark integral.
K_epsilon is paired. The first-order small-mark term cancels because
a-b is even. For fixed epsilon and e, bounded relative derivatives
and DPR12 make the paired integral absolutely finite. The large
marks are included and finite.

One may justify DPR14 by truncating the mark measure symmetrically,
using the L1 chain rule for (p,q)->p log(p/q)-p+q on a cone where the
ratio is bounded, then removing the truncation. Near the start of
source injection the same identity is used after a positive time;
the entropy bound tends to zero with the total injected mass.
Thus its integrated identity has the correct zero initial face.

The REACTION term is bounded in absolute value by

    C[H(m|n)+m(1)+n(1)],

using |m log R|<=h(m,n)+m+n pointwise. The exact SOURCE term obeys

    B0 log R+B1(1-R)
                   <=B0 log(B0/B1)-B0+B1.           (DPR16)

This is the scalar convex dual inequality, not an assertion that
the source term vanishes or is positive. DPR16 and DPR13 give a
finite upper production bound with logarithmic epsilon dependence.
The complete signed source in DPR14 is retained whenever an equality
is used.

For a full stable auxiliary shear distribution p_a(e), the endpoint
entropy and the upper source-production bound have a finite average:
int p_a(e)log(1+C|e|/epsilon)de<=C_a(1+log(1/epsilon)).
This fact alone does NOT justify separating and averaging every
signed collision term or the negative part of the source term over
unbounded e. An equality with such terms must retain their canonical
combined limit unless an additional integrability estimate is supplied.

There is also a fully finite auxiliary option. Rerun QSD with the
fixed subdensity

    pi_(a,R)(e)=p_a(e)1_(|e|<=R).                   (DPR17)

Choose R once large enough that GSL's positive compact common-source
kernel still has its required shears. Its source floor remains
strictly positive. Every fine upper bound is dominated by the former
full p_a bound, and every actual physical mark and continuation remains
unchanged. All previous error estimates hold with this smaller
positive auxiliary measure. On this fixed bounded shear set DPR14
may be integrated absolutely; its constants may depend on R and
epsilon. This truncates an explicitly chosen auxiliary comparison,
not a physical jump tail.

## 5. The posterior-prior mismatch in the ACTUAL QSD current

DPR11 does not regularize the q_e term that QSD tests against m.
That term instead produces the row

    a_(e,epsilon)^[m](r,y,w)
      =int k_epsilon(y-z)qbar(r,z+E,w)m_r(dz)
                                             /m_epsilon(r,y).  (DPR18)

Indeed, for a smooth test phi, symmetric convolution gives

    <L_(qbar-qbar_e,r)^*m, k_epsilon*phi>
       =<L_(a_epsilon-a_(e,epsilon)^[m],r)^*
                                              m_epsilon,phi>.  (DPR19)

The shifted comparison row b_(e,epsilon)=a_epsilon(y+E,w) uses the
shifted PRIOR n_e in its conditional average. DPR18 uses m.
Consequently the exact decomposition is

    a_epsilon-a_(e,epsilon)^[m]
      =(a_epsilon-b_(e,epsilon))
                         +(b_(e,epsilon)-a_(e,epsilon)^[m]).    (DPR20)

Only the FIRST difference appears in the relative-entropy equation.
The SECOND is a posterior-prior refit. More explicitly, let
Pi_(m,y)(dz)=k_epsilon(y-z)m(dz)/m_epsilon(y), and similarly
Pi_(n,y) with n=n_e. Then

    b_(e,epsilon)-a_(e,epsilon)^[m]
      =int qbar(r,z+E,w)[Pi_(n,y)-Pi_(m,y)](dz).     (DPR21)

The elementary bound by (Lambda-lambda) times their total-variation
distance is valid. No small native estimate for that conditional
distance is established here. In particular, finite entropy of the
OUTPUTS m_epsilon and n_epsilon does not identify their conditional
latent priors. Singular m and n can have disjoint latent supports
while both smoothed outputs are strictly positive.

There is a second independent passage to be justified in any use of
DPR19 for QSD: its actual test is g_e(U at S_e-F)^2 with the native
paired integrability of QSD19. DPR19 tests a convolution of a smooth
test. Replacing the actual field by such a convolution is a spatial
trace/conditional-variance step, not a consequence of weak
convergence of the smoothed measures. No such step is made here.

## 6. What the entropy bound does and does not pay

Even after the bounded auxiliary choice DPR17, DPR14 only says that
the signed mismatch K_epsilon minus its positive dissipation has the
displayed entropy, reaction and source ledger. It does not give an
absolute bound on K_epsilon, let alone a bound for QSD's different
current with the refit DPR21.

A pointwise likelihood Young bound would insert

    a log(a/b)-a+b

under the infinite small-mark measure. Bounded ellipticity alone
does not make that integral finite: if a/b stays different from one
as |w| decreases to zero, its mark integral diverges. Original
evenness instead makes the PAIRED expression in DPR15 finite.
Replacing it by the divergent positive bound would destroy that
cancellation.

Likewise, the logarithmic endpoint bound O(log(1/epsilon)) is not
by itself multiplied by the native fidelity d_src. A new inequality
must supply such a factor while retaining DPR20--21 and both sources.
The conditional estimates C sqrt(d_src log(1/epsilon)) or
C d_src log(1/epsilon) would be useful, but neither follows from
DPR13--16.

Audited CRF now controls native Bellman near-bit values at EVERY
compact restart by the actual raw clipped-profile error there.
It does not turn LFB's fine CLASSIFIER risk into raw-profile error
at a translated point. For example an alpha-Holder cusp can have
raw error epsilon^alpha at a displaced point even when a constant
label classifier has zero risk. This is only a logical test of that
inference, not a native counterexample or a target obstruction.

There is a safe posterior version. For any actual label I, bounded
F in [0,1], and observation Y,

    E Var(F|Y)
       <=2 E Var(I|Y)+2 E|F-I|^2.                  (DPR22)

It follows by testing the conditional variance against E[I|Y].
Thus LFB-type same-law classifier control and native F fidelity do
control posterior-smoothed F. But QSD also contains the common
sheared U evaluated on the latent state, and q_e evaluated under the
ORIGINAL latent prior. Replacing those quantities by output posterior
fields introduces exactly the extra conditional variance and refit
in DPR18--21. The retained positive QSD square S_a is the next
available resource against which those terms must be tested.

## Exact inputs and current obligation

- QSD v1, spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md,
  b2a3a73f191efa766fc21411a36ad74e2e478f8c;
  root audit 0b62b8ea3c2f2ae01c5835f5b5494e276e2f3976.
- GSL v1, 03a0b2b480ae49193e12665f8cb1baeb61fc7044;
  root audit d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c.
- NLA v2, ../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially NLA7 and
  the exact canonical full natural generator.
- CRF v1, compact_restart_controlled_fidelity_for_the_same_native_bellman_fields.md,
  1ae38a19bba830441d0bf71021ecfc601dab4c3b;
  independent audit 35baa86187295863517d4fcd70827b42e1f15aa8.
- LFB v2, ../../2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe: the same-prior
  integrated classifier/Brier budget and its precise order of limits.

The new exact information is DPR3--5, the derivative-free posterior-row
regularization DPR9--11, and the explicit distinction DPR20--21.
The unresolved next action is to control that refit and the actual
same-field conditional variance using QSD's positive S_a, the native
harmonic/Bellman identities, and the literal source potentials.
A generic output entropy bound does not complete that action.

Fixed authorized window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC. The unrestricted target remains unresolved.
