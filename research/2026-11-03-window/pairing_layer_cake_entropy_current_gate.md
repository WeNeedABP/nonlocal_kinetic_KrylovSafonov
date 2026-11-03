# Layer-cake entropy currents retain an unpriced posterior-gradient test

Date: 2026-11-03. Author: `/root/intrinsic_pairing`.
Status: exact algebra, a strengthened SAC corollary, and an explicitly
BASE-LEVEL calibration. The actual same-row whole-graph entropy gate
remains open.

This note leaves the frozen SAC file unchanged. It records the stronger
unnormalized consequence requested by root, then tests whether a
threshold decomposition converts RBE's entropy current into the physical
tests paid by SAC. It does not: each threshold carries its own coarea
trace of the posterior, and the logarithmic range of levels remains.

## LCG1. Undoing the SAC logarithmic normalization is affordable

SAC, frozen `c60c838a3fcc6921a084ed092a3790d61366af6d`, proves for

    nu_h=(1+psi(a_h))mu/L_c,
    C_h=N_mu h_nu-N_nu h_mu,
    L_c=1+log(1+lambda+1/h),

that, for fixed smooth compact PHYSICAL C1 tests Phi,

    |h <C_h,Phi>|
       <=C ||Phi||_C1 h^(beta/(1+beta)).             (LCG1)

The constant unweighted population commutes with itself. Linearity in
the second population therefore gives the stronger raw-entropy statement

    |h <N_mu h_(psi(a)mu)-N_(psi(a)mu) h_mu,Phi>|
       <=C L_c ||Phi||_C1 h^(beta/(1+beta)) ->0.     (LCG2)

Thus the small result is not merely a consequence of dividing the
entropy by its logarithmic size. If APT's SAME-MODEL symmetric estimate
is invoked as in SAC6, its extra L_c factor is likewise absorbed by
the positive power of h. Its model qualification remains necessary.

The SAC audit also gives a useful technical clarification. The exact
Gaussian reduction uses a test F_e rather than a fixed F. At each fixed
h, apply SAC6's primitive identity to `F_e-F`; the needed derivative
seminorms tend to zero, and the true source mass is finite. This proves
the canonical e->0 commutator limit with the moving test. It does not
reverse the observation/age limit or bound a chart pullback.

## LCG2. The RBE scalar current is a different functional

At one fixed positive COMMON spatial observation, write

    rho=mu*g_e,  j=old position flux*g_e,
    n=recent age base measure*g_e,  j_n=recent flux*g_e,
    a=n/rho,  Q_lin=j_n-a j.

The RBE entropy current is

    mathsf C_(h,e)^psi
        =integral Q_lin partial_x log(1+a) dx.      (LCG3)

In the full-threshold version of the SAC algebra, the second component
of the LINEAR-age commutator is exactly

    C_lin,2=2(rho j_n-n j)=2rho Q_lin.

Hence

    mathsf C_(h,e)^psi
      =(1/2)integral C_lin,2
                      [partial_x log(1+a)/rho]dx.   (LCG4)

SAC applies also to the linear age population: its mass/moment bound is
uniform and its true phase source has mass O(1/h). But the multiplier
in (LCG4) is not one of SAC's fixed uniformly bounded physical C1
tests. Its posterior derivative is uncontrolled, and even a uniform
lower bound for rho is not available on the whole observed space.
Testing against a fixed smooth copied binary posterior is legitimate
with its derivative constants priced; that is not replacing the
multiplier in (LCG4).

The raw-entropy commutator in (LCG2), the linear-age commutator in
(LCG4), and the scalar RBE entropy current must therefore not be
identified. They are linked by the displayed algebra, with an explicit
unpaid test.

## LCG3. Exact level decomposition, including source and reverse faces

For z>=0 put `phi_z(a)=(a-z)_+`. Since psi(0)=psi'(0)=0 and
psi''(z)=1/(1+z),

    psi(a)=integral_0^infinity phi_z(a) dz/(1+z),
    log(1+a)=integral_0^infinity 1_(a>z) dz/(1+z).  (LCG5)

For every nonnegative x,y, the corresponding Bregman remainders satisfy

    D_psi(x||y)=integral_0^infinity
                       D_phi_z(x||y) dz/(1+z).      (LCG6)

The hinge derivative at the single level z=y may be chosen arbitrarily;
it does not affect the integral. All hinge Bregman terms are nonnegative.

At positive observation the level-current formula is the coarea identity

    mathsf C_(h,e)^psi
       =integral_0^infinity mathsf C_(h,e)^z dz/(1+z),
    mathsf C_(h,e)^z
       =integral Q_lin partial_x 1_(a>z) dx.        (LCG7)

The second line is a level-set distribution or the limit of its smooth
threshold approximants. It is NOT integration against a bounded
physical indicator alone: its spatial derivative is essential.

At fixed h the exact unobserved scalar distribution is, for almost every z,

    mathsf C_h^z=d E(a_h-z)_+
             +c E[(a_h-lambda)1_(a_h>z)]dt.        (LCG8)

Reverse Tanaka, equivalently smooth convex approximation in RBE, gives

    mathsf C_h^z
       =E sum_source {
           c[1_(g>z)-1_(a>z)]-D_phi_z(a||g)}delta_tau
         -E R_non^z.                               (LCG9)

Here a and g are the SAME actual incoming and receiving temporal traces
as RBE/FAT. `R_non^z` includes the reverse local-time part and every
non-source reverse-information jump. It is positive. Both endpoint
hinge-entropy faces remain in (LCG8), including their one-sided convention.

Integrating (LCG8)--(LCG9) with dz/(1+z) yields precisely RBE9--10.
At each fixed h, the source logarithms, original source Bregman term,
and reverse psi remainder are finite. Tonelli on their positive pieces
therefore justifies the integration; it is not a subtraction of infinite
level integrals.

## LCG4. Where the logarithm remains after level decomposition

On the fixed horizon define the actual source tails and level remainders

    s_h(z)=E sum_source 1_(g>z),
    i_h(z)=E sum_source 1_(a>z),
    r_h(z)=E R_non^z,
    j_h(z)=E sum_source D_phi_z(a||g).

Then the complete fixed-h current, with its entropy faces understood,
obeys

    h mathsf C_h^psi(J)
      =integral_0^infinity
            [s_h(z)-i_h(z)-h j_h(z)-h r_h(z)] dz/(1+z).
                                                            (LCG10)

LAC's actual receiving bound `E sum g<=C c` and constant source mass
give only

    s_h(z)<=min(lambda |J|, Cc/z).

Consequently its weighted integral has the generic upper bound
`lambda |J| log c+O(1)`. By contrast, predictable incoming compensation
gives a uniformly bounded integral of i_h, and LAC pays the integral
of h j_h by an additive constant. The unresolved comparison is exactly

    integral [s_h(z)-h r_h(z)] dz/(1+z)<=C.          (LCG11)

The potentially critical levels are `1 << z << c`. A bound for EACH
level by a structural constant still sums to log c. A proof needs a
source-sensitive cancellation or a summable level gain on these same
actual traces. Splitting into dyadic levels does not provide that gain.

Replacing the level indicator by a smooth function of a introduces
`partial_x a` divided by its threshold width. Integrating the resulting
cost gives the variation of `log(1+a)`, which is not bounded by the
ordinary age moments. Thus the layer representation does not turn
(LCG3) into a family of uniformly paid physical tests.

## LCG5. A smooth base calibration retaining the full linear equations

The following example isolates that last inference. It is a calibration
of the BASE equations, Gaussian observation, and posterior moments. It
is NOT an actual stable kinetic law, a whole-graph source history, or
a counterexample to the research target or to FPE's phase theorem.

Work on the unit spatial torus. Take a smooth nonnegative unimodal bump
b supported in (-1/4,1/4), with integral one. For integers c->infinity
set h=1/c, k=c^2, and define the periodic bump

    b_c(theta)=c sum_(m in Z) b(c(theta-m-1/2)).

It has mean one, support fraction O(1/c), height O(c), and second moment
`c integral b^2`. Choose a fixed sufficiently small epsilon>0. Let

    m_t=1-exp(-ct),
    a_c(t,x)=m_t+epsilon theta(t)[b_c(kx)-1],

where theta is a fixed smooth switch, zero on an initial interval and
one on the retained positive-time strip J. The switch starts after a
fixed positive time. For large c and small epsilon, a_c>=0 everywhere;
on the switched region it is bounded below by a fixed positive constant.
It starts at zero and has exactly the standard mean m_t.

Let P_c be a periodic primitive with

    P_c'=1-b_c,       ||P_c||_infinity<=C,

and choose old density/flux and recent flux by

    rho=1,  j=0,
    j_c(t,x)=[epsilon(c theta+theta')/k]P_c(kx).

Direct differentiation gives the EXACT linear age-base equations

    partial_t rho+partial_x j=0,
    partial_t a_c+partial_x j_c=c(1-a_c).          (LCG12)

The recent mass is m_t; the source rate is one in this calibration.
Moreover

    integral a_c^2 dx
       =m_t^2+epsilon^2 theta^2[c integral b^2-1].

Taking epsilon small makes this compatible with the ordinary Poisson
second-moment upper scale `m_t^2+(c/2)(1-exp(-2ct))`; before the switch
the variance is zero. Higher fixed moments have the usual O(c^(p-1))
spike scale. The base equations have not been achieved by discarding a
time face.

On J, where theta=1,

    ||j_c||_infinity<=C epsilon/c,
    ||h(2rho j_c-2a_c j)||_L1(J x torus)<=C/c^2.    (LCG13)

Thus the normalized linear commutator tends to zero even in MASS, which
is stronger than the physical negative-norm conclusion of SAC.

Nevertheless, the fine entropy current is

    mathsf C_(h,0)^psi(t)
       =integral j_c partial_x log(1+a_c)dx
       =c epsilon integral [b_c(kx)-1]log(1+a_c)dx.

The bump carries mass one at height comparable to c; its complement
has a bounded positive background. Direct rescaling of the bump gives,
uniformly on the fixed strip J,

    h mathsf C_(h,0)^psi(t)=epsilon log c+O(1).     (LCG14)

This is the critical logarithm. It is paired with an unbounded posterior
gradient, so it does not contradict (LCG13).

## LCG6. The same calibration has excellent coarse Gaussian entropy

Use the periodic Gaussian with spatial standard deviation e. Since
`a_c-m_t` has only frequencies that are nonzero multiples of k and its
Fourier coefficients have absolute value at most epsilon,

    ||a_c*g_e-m_t||_infinity
       <=C epsilon exp[-C_0(k e)^2],       k e>=1.   (LCG15)

For every e>=h, one has k e>=c. Its centered entropy relative to rate one
therefore obeys, on the fixed positive-time strip,

    integral [r log r-r+1]dx
       <=C[exp(-C_1 c^2)+exp(-2ct)],
    r=a_c*g_e.                                    (LCG16)

There is even a direct small transportation cost: the normalized recent
density a_c/m_t and the uniform density have equal mass in every cell
of length 1/k. Coupling inside each cell yields

    W2^2((a_c/m_t)dx,dx)<=1/k^2=h^4.               (LCG17)

Thus a true same-base W2/Gaussian coarse bound of order h^2/e^2, and
even the stronger bounds (LCG13), (LCG16), do not ALONE control the
fixed-h fine entropy current. For each fixed c, letting e decrease to
zero recovers (LCG14). Keeping e>=h misses that fine contribution.

The exact missing premise in this calibration is the actual full-phase
same-row source/reverse balance and its whole-graph/source chronology.
If one realizes the displayed base moments by two velocity streams,
the resulting phase-source variation is much larger than the actual
FPE budget, and that artificial representation is not an admissible
replacement. The example only disproves a proposed inference which
uses the base equations, ordinary moment scales, coarse entropy, and
small physical commutator while leaving the source/current test
identification unpaid.

## LCG7. Continuation gate and provenance

The next useful action is to use the actual phase/source structure to
control the level-set pairing in (LCG7), or to prove (LCG11) with its
receiving and reverse terms together. A fixed smooth copied posterior
can be tested by SAC and has an ordinary spatial source trace, but a
further identity must relate it to this posterior-gradient current.

RBE: `../2026-11-02-window/current_reverse_entropy_source_bregman.md`,
blob `5007e48bfa7d942b4b23831442a2ebb1693fe592`, read completely.
LAC: `../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md`,
blob `e66b02c47e844a23d47258155a76a595dac243a4`.
SAC: `pairing_signed_age_current_physical_cancellation.md`,
blob `c60c838a3fcc6921a084ed092a3790d61366af6d`.
Independent SAC audit:
`communication_audit_signed_age_physical_cancellation.md`,
blob `f895fb46908ab415709bcc1350a06e2bbed385d3`.

The unnormalized corollary was independently pointed out by root and
the auditor. The layer identities and the smooth base calibration are
new derivations here. No complete target result is claimed.
