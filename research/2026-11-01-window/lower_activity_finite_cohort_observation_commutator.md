# Finite-width cohorts and the exact rational-observation commutator

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: written auxiliary identities and sharpened collision estimate;
independent reconstruction requested. The transport commutator remains
unpaid. No target resolution is claimed.

## FCO1. Keep a finite cohort width

On one actual law, retain the births in a fixed deterministic interval
I=[u,u+a], a>0. Let f_I(t) be their unnormalized population, continued
under the actual postbirth paths. Equivalently this is the integral
over r in I, r<=t, of the actual receiving source at r followed by its
actual conditional future. For history-dependent constructions this
propagation is on the history space; no phase-only Markov reduction is
presumed. In weak form,

    T f_I=c_I+1_I S,       T=partial_t+v.grad_x.

The whole population mu has `T mu=c_mu+S_all`. The cohort can be
normalized by a or kept unnormalized. Exact birth-age slices are not
assumed to have densities relative to mu; all formulas below keep the
positive width and its valid cap.

Apply the SAME observation O=gamma_e^x*p_R^v to both populations and
sources. Write m=O mu, n=O f_I, r=n/m. Positive e and common ratio
regularization may be retained first. For an actual latent velocity u
and observed v define

    Z_m=O[(v-u)mu],       Z_n=O[(v-u)f_I].

These are observation-noise first-moment densities. They are well-defined
locally and have the usual global noise second-moment bound, even if an
untruncated original velocity first moment is unavailable. The observed
physical fluxes are exactly

    J_m=v m-Z_m,       J_n=v n-Z_n.                  (FCO1)

## FCO2. The observable old posterior and the two commutators

Disintegrate the actual old history law through the observation. Let
barK_mu(v,dw) be the conditional expectation of the original jump row
under that old posterior (with physical time/position arguments and
history variables retained). Each row remains even in w. Let

    b_mu=v-Z_m/m.

The old observed population evolves under the common drift b_mu and
the forward jump operator barL_mu^*, plus O S_all. The cohort instead
has its own conditional history posterior. Define its collision
commutator by

    E_coll=O c_I-barL_mu^* n.

Then the exact pair equations are

    partial_t m+div_x(b_mu m)=barL_mu^*m+O S_all,

    partial_t n+div_x(b_mu n)
       =barL_mu^*n+E_coll+div_x(Z_n-r Z_m)+1_I O S.    (FCO2)

This identifies the failure of intertwining. The initial receiving
source domination `O S<=C O mu` is a statement at birth. Propagating
it by a common observable Markov semigroup would require controlling
both E_coll and `div_x(Z_n-r Z_m)`. Positivity of the source does not
make either commutator vanish.

In relative entropy the common drift cancels, and the common jump
operator dissipates entropy. For logarithmic entropy its dissipation
is the integral of

    -m(v)barK_mu(v,dw)
       [r(v)log(r(v)/r(v+w))-r(v)+r(v+w)].

Adding the collision commutator reconstructs the ACTUAL collision term

    C_coll=integral log r (O c_I)-r(O c_mu).           (FCO3)

The transport commutator contributes exactly

    P_R=-integral (Z_n-r Z_m).grad_x log r.            (FCO4)

No two conditional rows have been identified in FCO2--4.

## FCO3. A sharper cap-independent collision payment

Assume the already specified upper-q truncation, or the bounded-increment
actual law. This assumption is essential here: an untruncated stable
tail need not have the polynomial moments used below. Uniformly in
every incoming history, the row satisfies

    integral |w|^2 Omega_R(w)^2 K_history(dw)<=C_R,   (FCO5)

where Omega_R is the rational observation's fixed polynomial moderation.
For an upper-q Gaussian-tilt representation the contribution of each q
is at most C_R q, and `integral_0^qmax q nu(dq)<infinity`. In the bounded
increment law, compactness and sigma<2 give FCO5 directly.

Every positive rationally observed density g satisfies

    |D_v g|+|D_v^2 g|<=C_R g,
    g(v+w)<=Omega_R(w)g(v).

Therefore the ratio r=n/m has

    |D_v^2 log r|<=C_R,
    |D_v^2 r|<=C_R r,
    r(v+w)<=Omega_R(w)^2 r(v).                       (FCO6)

The constants do not depend on the cap of r, the cohort width, the
spatial blur, or the source mass. Symmetric Taylor expansion of the
ACTUAL even row now gives

    |L_history(O^* log r)(u)|<=C_R,
    |L_history(O^* r)(u)|<=C_R (O^*r)(u).             (FCO7)

Here O^* is the common observation acting backward on a test. Its
positive velocity convolution preserves the derivative and moderation
bounds. The first inequality uses only the uniform Hessian of log r;
the second uses FCO5 and the relative Hessian of r. No coefficient
derivative is taken.

Use the weak actual forward equations in FCO3 and integrate FCO7 against
the two ACTUAL weighted history populations. Since
`integral mu O^*r=integral m r=mass(n)`, one obtains

    |C_coll(t)|<=C_R mass(n_t).                       (FCO8)

This improves the earlier bound with a log(1/h) cap factor. It applies
separately to any finite-width or exponentially discounted cohort on
the stated truncated actual law, and retains possible differences of
the old and recent posterior rows.

For rigor at zero ratios, use the perspective
`(r+delta)log(r+delta)-delta log delta`. Its new test is
`1+log(r+delta)` and its old test is
`delta log(r+delta)-r-delta log delta`. The positive density n+delta m
inherits the same rational derivative bounds. The first test costs
C_R mass(n), the delta correction at most C_R delta mass(m), and the
r test costs C_R mass(n). Let delta decrease to zero after combining
the terms. The bound becomes FCO8. This also avoids separately
integrating a logarithm at a zero cohort time.

## FCO4. What remains in a finite-width entropy evolution

The exact entropy equation, with the source terms still present, is

    d/dt integral n log r
       =P_R+C_coll
          +1_I integral (O S)(1+log r)
          -integral r(O S_all).                     (FCO9)

Thus FCO8 pays the ENTIRE collision contribution without a cohort-cap
logarithm. The whole positive source has its favorable sign. A receiving
source bound `O S<=C m_S` controls the positive logarithm, and SRG/TCP
can control the physical negative source logarithm under their stated
all-mark/ordinary-law hypotheses. None of these terms controls FCO4.

The obstruction can already be seen in pure transport: observing only
velocity with a positive rational kernel makes two different velocities
at the same position have mutually dominated observations. After any
positive free-flight time their positions differ, and exact spatial
observation separates them. In the present problem the stable lower
activity must prevent the corresponding full actual-law separation;
the smoothing kernel's initial moderation does not prove that by itself.
The inherited FAD file gives a positive-source actual finite-activity
version; it is not an admissible target counterexample.

## FCO5. Consequence for the physical part of the future-heat estimate

Disintegrating the physical recent cohort into finite birth intervals
retains FCO2--9 for each component. Subadditivity of positive heat loss
can then sum valid component estimates. It does not supply an initial
common observable semigroup: each component still carries FCO4, the
posterior covariance of its weight with the unobserved true velocity.

Consequently the current bottleneck after FGR's bounded-remainder
payment can be stated without the old collision logarithm: prove a
signed same-law bound for FCO4, or an intertwining/entropy propagation
estimate that includes this exact hidden-velocity transport commutator.
Replacing the actual dynamics by the observed old generator drops that
term and would be the first invalid step.
