# Backward reference selection for the original-law continuation residual

Date: 3 November 2026. Author: /root.
Status: complete auxiliary candidate; independent reconstruction requested.
Abbreviation: BOR. The unrestricted target remains unresolved.

PCR selects a reference FORWARD using the original profile under reference
occupation. Here the additive test is constructed BACKWARD from its terminal
value, selecting its row using the ORIGINAL occupation and u-c. No energy is
transferred to reference paths. The resulting nonnegative Jordan term is an
unpaid sufficient condition, not an estimate that it is small.

## BOR1. Exact actual-law data and test class

Put T=1, nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Two GIVEN conservative kinetic
laws P_i, i=0,1, have initial phase supports in one fixed compact set.
Their predictable even rows k_i(t,omega,w) lie in [lambda,Lambda].
They may read full history. Velocity has no continuous martingale part
and zero symmetric-truncation drift; X'=V. No existence assertion for a
raw Borel martingale problem is made.

The common receiving function c(t,z) is jointly continuous, 0<=c<=1.
Under each actual law, its wrong color C_0=c, C_1=1-c satisfies

    C_i(t,Z_t)=C_i(0,Z_0)+N_i(t)+B_i(t),
    sup_t E_i C_i(t,Z_t)+E_i TV(B_i)<=C alpha,
    E_i integral Gamma_(k_i)c dt<=C alpha.              (BOR1)

Here B_i is continuous predictable finite variation and N_i is a true
square-integrable martingale. Actual receiving increments are used in
Gamma. These are precisely the MRP/EMR conditional inputs.

The COMMON terminal test F is in [0,1] and has a structural same-time
kinetic C^alpha modulus, where

    0<alpha<=alpha_0<min(1,sigma/2).

Its modulus constant, the constants in BOR1 and the initial compact set
are fixed. F can be c(1,.) or CPT's spatial posterior test. Retain its
actual conservative terminal error

    e_F=E_0 F(Z_1)+E_1[1-F(Z_1)].                       (BOR2)

For F=c(1,.), e_F=O(alpha). For CPT tests this retains their genuine
death/terminal errors; none is silently replaced by O(alpha).

For a deterministic measurable even a(t,w) in [lambda,Lambda], write

    u^a(t,x,v)=E_a F(x+(1-t)v+Y_(t,1),v+W_(t,1)),       (BOR3)

where the additive noise has phase increment ((1-s)w,w) at physical
time s. Thus (partial_t+v.grad_x+L_a)u^a=0 almost everywhere in time.

## BOR2. Uniform admissibility for all deterministic additive rows

EMR and ERC's test estimates hold uniformly for this additive class, not
only a constant isotropic reference. Split a=lambda+(a-lambda).
The first part is an independent isotropic stable kinetic noise. Condition
on the complete second additive noise. Its terminal contribution is a
fixed phase translation, which preserves the terminal same-time kinetic
Holder seminorm. Apply the baseline estimates to that translated F and
average. With h=1-t,

    ||D_v u^a(t)||_infinity <= C h^((alpha-1)/sigma),
    ||D_v^2 u^a(t)||_infinity <= C h^((alpha-2)/sigma),
    sup_z integral |delta_w^2 u^a(t,z)|nu(dw)
                                           <= C h^(-1+alpha/sigma),
    sup_z Gamma_(k_i)u^a(t,z)
                                           <= C h^(-1+2alpha/sigma). (BOR4)

D_v differentiates CURRENT velocity; at the terminal variables this
includes h D_x. The actual additive receiving shift is (h w,w).
For |w|<=h^(1/sigma) use the gradient bound for Gamma and the Hessian
bound for the centered generator response. For larger w the terminal
kinetic Holder estimate gives |Delta_w u^a|<=C|w|^alpha, with boundedness
paying infinity. Splitting the integrals proves BOR4. The fixed strict
alpha_0<sigma/2 makes the large-mark constants uniform. Time integration
retains its explicit 1/alpha factor; nothing is asserted at alpha=0.

The baseline derivative facts admit the same direct proof as FRA6.
At unit time, condition the isotropic stable kinetic noise on its positive
sigma/2-stable subordinator. It is then a Gaussian phase vector. Clock
masses on two separated time intervals give a covariance lower bound by
their minimum times a fixed positive phase matrix. The Laplace transform
of those positive clock masses gives every negative moment. Their positive
moments below sigma/2, together with Holder, give weighted L1 Gaussian
derivative bounds for powers below sigma. Scaling and the terminal Holder
subtraction give the first bound in BOR4, including h D_x. This is an
additive baseline argument, not an original-law density assertion.

On compact preterminal strips, u^a has uniformly bounded spatial derivatives
and a locally bounded absolutely continuous time derivative. The backward
equation is valid almost everywhere even if a is only time measurable.
Time mollification, localization and the integrable bounds in BOR4 justify
original-law Dynkin. Consequently

    d_i(a):=E_i F(Z_1)-E_i u^a(0,Z_0)
       = (1/2) E_i integral_0^1 integral
                      (k_i-a)delta_w^2 u^a(t,Z_(t-))nu(dw)dt. (BOR5)

The true terminal limit is paid for each fixed alpha>0. No derivative of
a and no source-to-receiver transposition of k_i occurs.

## BOR3. Backward selection on the full-horizon coarse region

Fix alpha>0 and rho>0. Set

    r_alpha(h)=rho h^((2-alpha)/(2sigma)),
    chi(t,w)=1_{|w|>=r_alpha(1-t)},
    v^a=u^a-c,
    A^a(t,w)=chi{E_1 delta_w^2 v^a(t,Z_t)
                          -E_0 delta_w^2 v^a(t,Z_t)}.         (BOR6)

There exists a deterministic additive a such that, almost everywhere,

    a=Lambda on A^a>0,     a=lambda on A^a<0,                 (BOR7)

with a=lambda outside the coarse region. Values on A^a=0 are immaterial.

### Explicit construction and limiting selection

Choose a uniform partition 0=t_0<...<t_n=1. Start with u_n(1)=F.
Having constructed the row after t_(j+1), hence u_n(t_(j+1),.), select
a_n on [t_j,t_(j+1)) to be Lambda or lambda according to the sign of

    1_{|w|>=r_alpha(1-t_j)}
      {E_1 delta_w^2[u_n(t_(j+1),.)-c(t_j,.)](Z_(t_j))
       -E_0 delta_w^2[u_n(t_(j+1),.)-c(t_j,.)](Z_(t_j))}.

Use lambda on the zero set. This is measurable and even. Evolve the
additive continuation backward across the interval with that fixed row.
This is a finite explicit recursion, not an assumed fixed point.

Extract weak-star convergence a_n -> a on the finite measure space

    dt (1 wedge |w|^2)nu(dw).

The limit is even and in the same interval. The future-noise Fourier
exponents are exactly

    integral_t^1 integral
       {cos[(eta+(1-s)xi).w]-1} a_n(s,w)nu(dw)ds.              (BOR8)

Weak-star convergence identifies the limiting exponent at every fixed
t,xi,eta. The common upper stable bound supplies uniform tightness and
positive moments of orders below sigma. The small-martingale/large-jump
split gives equicontinuity of these additive law curves. Since F is bounded
and uniformly continuous, its translated expectations converge locally
uniformly on compact preterminal phase/time sets to u^a. Equivalently,
combine Fourier identification, tightness, the uniform terminal Holder
modulus, and a compact net of translations. BOR4 and the baseline first
derivative bounds also give local equicontinuity in physical time away
from 1. Thus the grid delay in u_n(t_(j+1),.) disappears.

Each actual marginal curve is narrowly continuous: its jump compensator
has no deterministic-time atom, and X is continuous. On a compact time
interval these curves are uniformly tight. Joint continuity of c and
local uniform convergence of u_n therefore pass the expectations on
fixed compact mark annuli. The indicator boundary
|w|=r_alpha(1-t) has zero dt nu measure; its grid approximation converges
almost everywhere. Thus the delayed scalar quantities A_n converge
strongly to A^a on every compact preterminal time/mark set.

For any measurable b(t,w) in [lambda,Lambda], the discrete choice obeys
(a_n-b)A_n>=0. Multiply by a bounded nonnegative test on such a compact
set and pass to the limit using strong convergence of A_n and weak-star
convergence of a_n. Taking b=lambda and b=Lambda proves BOR7. Exhaustion
proves it almost everywhere. The same convergence of the coarse indicators
shows that a=lambda off the coarse region.

No terminal limit uniform in alpha was used. At each FIXED alpha the
coarse integral is absolutely bounded, simply by boundedness, by

    C integral_0^1 r_alpha(1-t)^(-sigma)dt
                                    =C rho^(-sigma)/alpha.    (BOR9)

This pays terminal/mark exhaustion separately from the compactness proof.
The constructed a is a deterministic time/mark function. Its offline
dependence on the deterministic marginal curves is not a conditioning of
an actual law on its future, or a feedback from the actual random state.

## BOR4. Original-source Jordan masses and the exact signed bound

For the selected a, define

    P=chi{E_1(delta_w^2 v^a)_+ + E_0(delta_w^2 v^a)_-},
    N=chi{E_1(delta_w^2 v^a)_- + E_0(delta_w^2 v^a)_+}.        (BOR10)

These are the Jordan masses on the DISJOINT labeled actual source spaces,
so A^a=P-N. This convention retains history-dependent rows. It does not
identify their values at an equal phase point under the two laws.

Let B be the corresponding signed expectation with each actual k_i
inserted into its own receiving response. Ellipticity yields
B<=Lambda P-lambda N. BOR7 gives

    B-a(P-N)<=(Lambda-lambda)min(P,N).                        (BOR11)

Thus, with

    R_i(a)=(1/2)E_i integral chi(k_i-a)
                                     delta_w^2(u^a-c)nu dt,

one has

    R_1(a)-R_0(a)
       <=(Lambda-lambda)/2 integral integral min(P,N)nu dt.   (BOR12)

Every expectation in BOR10--12 is under the ORIGINAL law. None is under
a reference occupation. If there is additionally one common state row,
the signed measure can instead be pushed to phase space; its total
variation can only decrease. The same scalar selection A and the same
algebra then permit that smaller Jordan version. The history-dependent
version above is the unconditional one being asserted.

The EMR decomposition is uniform for these selected rows, by BOR2 and
|k_i-a|<=C k_i. For 0<sigma<1, write L=log(e/alpha) and choose

    rho=(alpha^3 L)^(1/(4-sigma)),
    epsilon_alpha=C alpha^[2(1-sigma)/(4-sigma)]
                              L^[(2-sigma)/(4-sigma)].       (BOR13)

Then

    |d_i(a)-R_i(a)|<=epsilon_alpha ->0.                      (BOR14)

This pays the whole horizon, not a terminal-buffer truncation. Its coarse
original c response and fine u response are precisely those of EMR.
Sources remain the actual BOR1 sources. The laws here are conservative;
when CPT supplies their terminal test, its genuine death/exit error stays
in e_F.

## BOR5. Uniform endpoint overlap, including different additive rows

The additive endpoint laws q_i^a(1) have a common component of structural
mass m_*>0. Moreover this holds uniformly even for two DIFFERENT
deterministic additive rows a_0,a_1 in [lambda,Lambda].

Indeed split off the lambda isotropic stable kinetic baseline. Its
unit-time joint density is uniformly positive on any fixed compact set.
One direct lower-bound proof uses the same subordinator representation:
on an event of positive probability, clock masses in two separated time
intervals are bounded below and the total clock mass is bounded above.
The conditional Gaussian phase covariance then has all eigenvalues in
one fixed positive finite interval, giving a density lower bound on the
chosen compact set. The remaining independent additive noise has a
uniform stable upper-tail bound, so at least half its mass lies in one
fixed phase ball. Convolution, together with the compact initial phase
supports and their deterministic streaming, gives a uniform positive
density lower bound on a common unit phase ball. This supplies m_*.
No original-law density or state-coefficient continuity is used.

For the common F in [0,1],

    m_*<=Q_0^a F+Q_1^a(1-F)
        =e_F+d_1(a)-d_0(a).

Combining BOR12--14 gives the original-occupation gate

    m_*<=e_F+2 epsilon_alpha
         +(Lambda-lambda)/2 integral integral min(P,N)nu dt,
                                      0<sigma<1.             (BOR15)

It would therefore suffice to prove that the final Jordan term tends to
zero for the selected u^a-c in the complete normalized failure package.
THAT ASSERTION IS NOT PROVED HERE. The small bracket of c is not the
curvature of u^a-c.

## BOR6. Separate-label selection is also legitimate

Construct two tests u_i=u^(a_i) backward in the same way, now with
A_i=chi E_i delta_w^2(u_i-c). Choose a_1 to maximize a_1 A_1 and a_0
to minimize a_0 A_0. With

    P_i=chi E_i(delta_w^2(u_i-c))_+,
    N_i=chi E_i(delta_w^2(u_i-c))_-,

the frozen-source algebra gives

    R_1(a_1)<= (Lambda-lambda)/2 integral min(P_1,N_1)nu dt,
    -R_0(a_0)<=(Lambda-lambda)/2 integral min(P_0,N_0)nu dt.

The construction, EMR errors, and cross-reference overlap are unchanged.
Consequently

    m_*<=e_F+2epsilon_alpha
          +(Lambda-lambda)/2 integral
                         [min(P_0,N_0)+min(P_1,N_1)]nu dt.    (BOR16)

This permits sign cancellation to be assessed within EACH original label.
It does not assert numerical monotonicity relative to BOR15, because the
backward tests change as well. These references remain deterministic
after construction; neither reads an actual random state.

## BOR7. Result and precise limitation

The reference selection and its endpoint overlap are paid, and the
remaining curvature masses live under the original laws. The additional
original-to-reference occupation transfer needed by PCR is absent from
this particular gate. EMR's substantive continuation-error obligation
remains. AWO/BCMO warn against bounding arbitrary positive curvature
charges by a small bracket alone. Their missing normalized opposite-anchor
premises still matter. This note supplies no fixed-tuple counterexample
and no unrestricted Holder theorem.

Inputs: EMR, defect_entropy_moving_cutoff_residual.md,
badd6e46f0e7380cf14d952d7efcbc87311aee0f; ERC and CPT for the optional
terminal-test class. PCR, root_causal_paired_curvature_reference.md,
d2ab65f0e4fd79cb4ad9adb73202c59755bde00e, is the different forward
reference-occupation construction. The backward selection and
original-occupation gates above are derived here.

