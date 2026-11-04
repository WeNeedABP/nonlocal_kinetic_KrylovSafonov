# A canonical smooth coarse selector and a derivative-free signed-core limit

Date: 2026-11-04. Author: `/root/core_challenge`.
Status: written auxiliary theorem; independent reconstruction requested.
Abbreviation: CSL.

The native sequence in NCI can be passed to its continuous sharp profile at a
fixed core radius without differentiating that profile. Smooth the COARSE sign
selector at one fixed value width eta. The resulting actual finite-proposal
law depends continuously, in path-space total variation, on locally uniformly
convergent fields with the stated tails. The signed response then has a precise
limit through its endpoint-plus-coarse-work identity. The original coarse row
is retained as an actual weak-star subsequential limit; it is not freely chosen.

No bound making this limit small as alpha tends to zero is proved.

## CSL1. Input and selector

Fix one alpha in the NCI small range, one `0<r<=1`, and one `eta>0`. Let U be
the continuous sharp profile in the forward convention, on a fixed interval
[0,T] with an available fixed ancient future buffer. Use native W_n,k_n,g_n,
source exits zeta_n and S_n=T wedge zeta_n as in NCI. In particular,

    W_n -> U locally uniformly on the entire fixed time strip,
    |W_n(t,z)|+|U(t,z)|<=C(1+|z|)^alpha globally,
    ||g_n||_infinity ->0 on their valid source cylinders,
    0<2alpha<beta<min(1,sigma).                         (CSL1)

The global polynomial bound for W_n is NCI3, including its original large
exterior-velocity scale and spatial cutoff. The native exterior may be Borel;
it is eventually classical on every fixed compact. The balanced compact
initial tagged law is the same for all n at this fixed alpha.

Put `l=lambda/2`, `u=Lambda+lambda/2`, `m=(lambda+Lambda)/2`. For a field F,
define the actual tagwise row

    a_I[F](t,z,w)=l,                                      |w|<=r,
    a_I[F](t,z,w)=m-(Lambda/2)e_I tanh(delta_w^2F(t,z)/eta), |w|>r.
                                                               (CSL2)

It lies in [l,u], is increment even, and is a deterministic additive l
baseline plus a nonnegative finite perturbation of total potential rate
`M_r=Lambda nu(|w|>r)`. It therefore has a literal interlaced construction
from the prescribed tagged initial law. Denote the laws made from W_n and U
by Q_n and Q, respectively. Construct each globally using (CSL2); only its
source identity is stopped at the original equation exit. This global
extension is permitted because it retains the same stable upper bound.

## CSL2. The favorable coarse drift loses only C eta r^(-sigma)

At a source put delta=delta_w^2F. The actual coarse work relative to any
original row k in [lambda,Lambda] is

    A_(k,F)^I=(1/2) integral_(|w|>r) (k-a_I[F]) e_I delta nu(dw).

Using `|k-m|<=(Lambda-lambda)/2` gives

    (1/2)(k-a_I[F])e_I delta
       >=-(Lambda-lambda)|delta|/4
                           +(Lambda/4)delta tanh(delta/eta).

For every real y, `y tanh(y/eta)>=|y|-C eta`; for example the bounded
function `z(1-tanh z)` on z>=0 supplies a numerical C. Consequently

    A_(k,F)^I >=(lambda/4) integral_(|w|>r)|delta_w^2F|nu(dw)
                                     -C eta r^(-sigma). (CSL3)

Thus the SCG signed endpoint ledger remains valid with the additional
deterministic debit `C T eta r^(-sigma)`. The actual-law communication
component is unchanged because it requires only the shared baseline and
fixed potential proposal bound, not an exact discontinuous sign selector.

## CSL3. Exact agreement coupling gives path-space total variation convergence

Use the SAME initial tagged state, additive stable baseline, potential times,
potential marks and independent acceptance uniforms to construct Q_n and Q.
Their paths agree exactly until their first different proposal acceptance.
Between potential proposals the evolution is explicitly the common additive
baseline and free transport; no continuity theorem for a rough SDE is used.

Fix a phase radius B and proposal-mark cap M>r. Until the two paths disagree,
on `sup_(t<=T)|Z_t|<=B` and when every proposed mark has size at most M,
local uniform convergence gives

    |delta_w^2W_n-delta_w^2U|
       <=4 sup_([0,T] x phase radius C(B+M))|W_n-U|.

The normalized proposal acceptance probability in (CSL2) is Lipschitz in
this difference with constant `1/(2eta)`. The expected number of potential
proposals is M_r T. A union bound for the first disagreement, the stable
maximal beta moment and the potential mark-tail rate therefore give

    P(paths disagree by T)
       <=C B^(-beta)+C T M^(-sigma)
         +C T r^(-sigma) eta^(-1)
               sup_([0,T] x phase radius C(B+M))|W_n-U|. (CSL4)

The compact-containment event may be taken for Q alone up to the first
disagreement, since the paths are identical until then. Both full laws have
the same moment bounds if a symmetric version is preferred.

First send n to infinity with B,M fixed, then B,M to infinity. It follows
that the entire tagged path laws converge in total variation:

    ||Law_(Q_n)(I,Z_[0,T])-Law_Q(I,Z_[0,T])||_TV ->0.     (CSL5)

The exact coupling is stronger than a weak path convergence statement. It
will permit a rough n-dependent original row to be evaluated at IDENTICAL
source states on the high-probability agreement event.

## CSL4. The original coarse row has an honest subsequential limit

Extend each original k_n outside its valid source region by a fixed admissible
even row. On `[0,T] x R^(2d) x {|w|>r}`, use one strictly positive integrable
phase weight omega(z) and the finite coarse mark measure nu. This is a finite
measure space after restricting time. Its L1 is separable, so a subsequence
has a weak-star limit

    k_n -> k_bar in L_infinity(omega(z) dt dz nu(dw)),
    lambda<=k_bar<=Lambda,       k_bar(w)=k_bar(-w).    (CSL6)

The phase weight is only a compactness reference measure. It is not an
invariant weight or an extra premise for the target, and does not change
any actual law. Positivity of omega means the weak-star pairing applies
to every test integrable against ordinary dt dz nu after dividing its
density by omega.

For each fixed t>0, the law Q has an absolutely continuous phase marginal.
Condition on its last potential proposal before t: the remaining positive
time interval is a fresh additive kinetic evolution, whose characteristic
function is integrable. This is the same explicit density argument as
NCI4 and its independent audit. Hence the signed tagged occupation has a
density j(t,z), with

    E_Q integral_0^T e_I phi(t,Z_t)dt
                            =integral phi(t,z)j(t,z)dt dz.

The function `j(t,z)delta_w^2U(t,z)` is integrable against dt dz nu on
|w|>r. Indeed the polynomial growth in (CSL1), the stable beta moment and
alpha<sigma bound the integral of its absolute value. Therefore

    E_Q integral_0^T (1/2)integral_(|w|>r)
                       k_n e_I delta_w^2U nu(dw)dt
      ->E_Q integral_0^T (1/2)integral_(|w|>r)
                       k_bar e_I delta_w^2U nu(dw)dt.  (CSL7)

No density lower bound or uniform density upper bound is required here.
The initial singular spatial fibres occur only at t=0 and have zero dt
mass. Neither k_bar nor the Q law is identified with an old TSC law.

## CSL5. Pass the actual coarse work, endpoint and true exit

The same coarse pairing under Q_n with W_n instead of U converges to the
right side of (CSL7). Here are the needed uniform-integrability details.
For a field with the bound in (CSL1),

    integral_(|w|>r)|delta_w^2F(t,z)|nu(dw)
                                  <=C_r(1+|z|)^alpha. (CSL8)

The mark tail above M is bounded by
`C[(1+|z|)^alpha M^(-sigma)+M^(alpha-sigma)]`. The time integral in (CSL8)
has uniformly bounded second moment because 2alpha<beta and the actual
maximal beta moment is structural. On the exact-agreement event in CSL3,
the n-dependent rough k_n is evaluated at the same state; only the field
difference remains. On its complement, Cauchy--Schwarz and (CSL8) make the
integrated coarse error tend to zero. Truncate phase and mark tails first,
then use local uniform convergence on the remaining compact.

The same reasoning handles the a_I[W_n] part, using its Lipschitz selector
and bounded range. Removing the true exit from a coarse integral costs at
most `C_r L_n^(alpha-beta)` by (CSL8) and the phase maximal moment. Endpoint
values at a true jump exit have the polynomial envelope (CSL1), so NCI's
same tail bound pays their removal. Finally the compact initial law and
exact path coupling give convergence of initial and terminal field values.
The stopped original source contributes at most `T||g_n||infinity ->0`.

Thus all terms in the derivative-free signed identity pass to the limit.
No core Hessian or singular small-mark integral is passed separately.

## CSL6. The continuous-profile signed functional and its lower gate

Define

    J_bar_(alpha,r,eta,k_bar)(T)
      =E_Q[e_I(U(T,Z_T)-U(0,Z_0))]
        +(1/2)E_Q integral_0^T integral_(|w|>r)
             (k_bar-a_I[U])e_I delta_w^2U nu(dw)dt.     (CSL9)

It is finite and contains only endpoint values and a nonsingular finite
coarse integral. The original prelimit signed core responses converge to it:

    E_(Q_n) integral_0^(S_n) (e_I/2)
          integral_(|w|<=r)(l-k_n)delta_w^2W_n nu(dw)dt
                            ->J_bar_(alpha,r,eta,k_bar)(T). (CSL10)

The equality is a consequence of the exact stopped classical identity,
not an assertion that the continuous U has a pointwise core generator.
Different allowed subsequences may yield different original coarse limits;
their actual k_bar must be retained in (CSL9).

The SCG deterministic component and (CSL3), followed by the paid native
approximation/exit/source limit, imply

    J_bar_(alpha,r,eta,k_bar)(T)
          +C alpha+C T eta r^(-sigma)
                               >=c r^(2sigma(1+sigma)). (CSL11)

For one fixed r, choose eta>0 sufficiently small ONCE so that its displayed
debit is below half the positive common mass. Then a proof that this specified
J_bar tends to zero along a sharp alpha-sequence would close the contradiction.
The selector width need not subsequently tend to zero. This fixed-width
observation removes an optional limiting parameter, not the mathematical debt.

## Scope and next obligation

CSL proves canonical finite-proposal law selection, strong path-law convergence,
and an exact derivative-free representation of the surviving signed response.
It does not prove it has a favorable sign or that it vanishes. Weak-star
compactness of the original coarse coefficients is legitimate because the new
finite-proposal law has a density, but that compactness does not turn k_bar
into a freely adjustable realizing row for U's full singular equation.

The next concrete analytic task is to exploit the original homogeneous
viscosity/native dynamics to bound (CSL9), with fixed r and eta, using the
native sharp alpha information. The old full-TSC source budget cannot simply
be evaluated under Q. A distributional or adjoint argument must justify its
own remaining original-source pairing.

Inputs inspected: NCI and its audit in this directory; SCG1--4 and SCG6;
MRP/NCI upper-stable moment arguments; and FCS's extreme-row algebra.
The complete target remains unresolved.
