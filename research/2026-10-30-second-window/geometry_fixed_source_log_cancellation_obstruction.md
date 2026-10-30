# An actual obstruction to unconditional fixed-source logarithmic cancellation

Date: 2026-10-30. Author: /root/label_geometry.
Status: written proof; independent audit requested. This tests one specific
proposed estimate in OBE, using an inherited actual-law example. It is not
a counterexample to the kinetic Holder target or to a statement that also
uses a physical-time readable spatial label.

## FLC1. The estimate being tested

For a fixed actual birth source, OBE11--12 retain the signed conditional
velocity source quantity

    S(h)=integral psi(t) lambda(t)
          [KL(kappa_(h)||a_(h))-KL(kappa_(h)||b_(h))]dt,

where a,b,kappa are the old, recent and receiving velocity probability
densities after the same velocity observation of scale R(h). At a fixed
positive observation scale, all terms are finite. The difference means
the combined integral of log(b/a), never infinity minus infinity.

The proposed unconditional improvement would be

    integral_a^b S(h) dh/h <= C log(b/a)+C,           (FLC1.1)

at the kinetic collision scale R(h)=h^(1/sigma), with a fixed receiver and
constants independent of a. The actual law below disproves (FLC1.1).
Thus a valid closing cancellation must use more than the stable bounds,
actual fixed-source marking, common observations, and finite moments.

## FLC2. Actual velocity law and fixed source

Use the nonkinetic, one-dimensional shell-resonant law from HPS1--5:

    research/2026-10-28-continuation/
      row_shell_resonance_pure_phase_singularity.md.

Its increment-even kernel has the fixed stable bounds lambda,Lambda and
every actual finite-time occupation is purely singular with respect to
dt dv (periodization on the circle implies this also on the line). Start
from its compact smooth velocity law. On a fixed horizon [0,T], apply
GMS's bounded-density suppression of all jumps larger than a fixed R0.
The resulting actual law Q is absolutely continuous with respect to the
original path law, so its occupation is still purely singular. Its jumps
are bounded, its initial velocity is bounded, and all finite-horizon
velocity moments are finite. This uses an actual law, not a formal
singular forward measure.

Choose once and for all a smooth, even, compact increment probability
density Gamma, positive near zero and supported in |w|<R0. Choose a fixed
q>0 so q Gamma(w)dw is dominated by the actual jump compensator. Freshly
mark this channel, let N have deterministic rate q, and put W=2^(-N).
The USP population and its receiving source are

    mu_t=E_Q[(2-W_t)delta_(V_t)],
    Lambda_t(dv)=(q/2) E_Q[W_t Gamma(v-V_t)]dv.       (FLC2.1)

The product identity uses postmark receiving velocity and the factor
one half, as in USP/GMS. The mass and source mass are explicit:

    M(t)=mu_t(R)=2-exp(-qt/2),
    lambda(t)=Lambda_t(R)=(q/2)exp(-qt/2).            (FLC2.2)

Write Lambda_t=lambda(t) B_t(v)dv. The receiving law has density bounded
by ||Gamma||_infinity and a finite integrated logarithmic moment. In
particular Lambda=dt Lambda_t is absolutely continuous with respect to
dt dv, has positive mass on every positive time interval, and is singular
with respect to mu=dt mu_t, because the latter is purely singular.

There is no x variable and no transport contribution in this example.
It tests the collision/source part of the proposed estimate directly.

## FLC3. Exact recent population and its source limit

For t>h define the recent population by the actual retained continuations:

    nu_(h,t)=h^(-1) E_Q[(W_(t-h)-W_t)delta_(V_t)].    (FLC3.1)

Its path weight is the sum, divided by h, of the birth weights W_(u-)/2
at selected jumps in (t-h,t]. Therefore h nu_h<=rho<=mu, and its exact
age equation has source (Lambda-nu_h)/h. The old and recent conditional
collision rows need not agree; OCE permits their different even rows.

The recent mass is

    L_h(t)=exp[-q(t-h)/2](1-exp[-qh/2])/h.            (FLC3.2)

On any compact time strip inside (0,T), L_h is bounded above and below
by positive constants for sufficiently small h. The base ratio
Q_h(t)=L_h(t)/M(t) has the same property.

Actual right continuity and the finite source give

    nu_h -> Lambda weakly on compact interior time strips as h down to 0.
                                                               (FLC3.3)

For completeness, express nu_h against a bounded continuous compact
test phi(t,v) as the marked-source expectation of

    h^(-1) integral_0^h phi(u+a,V_(u+a)) da

under the original postmark continuation born at time u. For almost
every marked source history, right continuity makes this converge to
phi(u,V_u), where V_u is the postjump velocity. The bounded test and the
finite marked source justify dominated convergence. Physical endpoints
are removed by the compact test; GMS moments supply tightness in v.

## FLC4. Entropy necessarily diverges at every vanishing observation scale

Fix a smooth psi>=0 compactly supported in (0,T), positive on a nonempty
interval, and choose b smaller than the distance of its support from
time zero. Convolve only in v with the Cauchy density p_R and set

    m_h=p_(R(h))*mu,    n_h=p_(R(h))*nu_h,
    r_h=n_h/m_h,        R(h)=h^(1/sigma).

The densities are strictly positive, retain 0<r_h<=1/h, and have masses
M(t), L_h(t). Let Phi(r)=r log r-r+1 and define

    H(h)=integral psi(t) m_h(t,v) Phi(r_h(t,v))dt dv.

Since R(h)->0, the weighted pair (psi m_h,psi n_h) converges weakly to
(psi mu,psi Lambda). Relative perspective entropy is weakly lower
semicontinuous. The limiting numerator is a nonzero measure singular
with respect to the limiting denominator, so

    H(h) -> infinity as h down to 0.                 (FLC4.1)

This conclusion holds for EVERY vanishing observation scale, not only
the displayed power. At the same time the recent cap gives

    0<=H(h)<=C0+C1 log(1/h)                          (FLC4.2)

for sufficiently small h. The constants depend on this fixed receiver,
time strip and law, not on h.

Disintegrate after observation:

    m_h=M a_h,    n_h=L_h b_h,    p_R*Lambda=lambda kappa_h.

The entropy identity

    H(h)=integral psi M Phi(Q_h)dt
                       +integral psi L_h KL(b_h||a_h)dt

shows that the conditional velocity entropy diverges as well; its base
part is bounded because Q_h stays in a fixed compact subinterval of
(0,infinity). At every fixed h the KL terms in FLC1 are finite by OBE's
polynomial lower bounds and the paid logarithmic moments.

## FLC5. Exact age balance forces superlogarithmic signed source production

Use the Shannon perspective entropy. The recent source contribution is

    h^(-1) integral psi (p_R*Lambda-n_h) log r_h
      =-H(h)/h + h^(-1) integral psi(M-L_h)dt
                         + h^(-1) integral psi(p_R*Lambda)log r_h.

Since log r_h=log Q_h+log(b_h/a_h), the last integral equals

    S(h)+integral psi lambda log Q_h dt,              (FLC5.1)

where S is exactly FLC1. The additional base terms are bounded uniformly
in h. The denominator source contributes

    integral psi(p_R*Lambda)(1-r_h)<=integral psi lambda,

so its positive part is uniformly bounded. OCE applies to the different
actual conditional rows and bounds the signed collision term by

    C R(h)^(-sigma) integral psi L_h dt <= C/h.

The contribution caused solely by the increasing common Cauchy scale
is nonpositive. The physical-time cutoff term has magnitude at most
C[1+log(1/h)] by FLC4.2 applied with |psi'| in place of psi. Consequently,
in the distributional age sense,

    H'(h)+H(h)/h
       <= S(h)/h+C/h+C[1+log(1/h)].                 (FLC5.2)

These calculations may first be made after a fixed common time
regularization. On compact interior strips, weak continuity of the
actual laws, the smooth positive velocity observation, its uniform
relative derivative bounds, and the finite moments pass every fixed-age
term to the stated formula. Alternatively the regularized inequality
may be retained under a liminf; the conclusion below is unchanged.
No raw phase density or source Radon--Nikodym derivative is used.

Integrating between a and b gives

    integral_a^b S(h) dh/h
      >=H(b)-H(a)+integral_a^b H(h)dh/h
                                -C log(b/a)-C_b.   (FLC5.3)

By FLC4.1 the logarithmic average of H tends to infinity. By FLC4.2,
H(a)/log(b/a) remains bounded. Therefore

    lim_(a down to 0) [log(b/a)]^(-1)
                      integral_a^b S(h)dh/h=+infinity. (FLC5.4)

This contradicts the proposed universal estimate FLC1.1. In particular,
the negative KL(kappa||b) term cannot supply an unconditional cancellation
of the positive source logarithm at this critical vanishing scale.

## FLC6. Consequence for the actual research gate

The source is fixed, actual, finite, diffuse in receiving velocity, and
generated by a genuine stable lower channel. All global moments needed
for this calculation are paid. Thus the obstruction is not caused by an
abstract source disconnected from the dynamics or by missing tails.

The spatial base in this nonkinetic test is only physical time. It has
no singular spatial carrier and no nontrivial spatially readable bit.
FLC5.4 therefore does not rule out a cancellation localized to the PSH
singular base component, or one using the full immutable-label/ancient
field structure. It rules out using source marking alone to erase the
fixed-source logarithm. Any such stronger proposed cancellation must
state where the spatial label or affine-hyperplane information enters.

It also does not rule out cancellation in the FULL conditional-velocity
entropy identity after subtracting that identity from the phase balance.
In this velocity-only example, the divergent conditional entropy carries
all of the phase divergence and disappears completely from the bounded
base entropy. Bounding its source term separately is the estimate
disproved here; retaining its entropy derivative, collision term and
other signed terms is a different operation.

The averaged-count matched-scale sources of ACS/ACE evade this example's
conclusion because their receiver and latent population vary with h;
their source converges toward the old conditional velocity law. They do
not retain the fixed nonzero normal source moment used in FLC4 or RSE.
