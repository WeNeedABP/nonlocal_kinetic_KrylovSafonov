# Student profile birth, exact refits, and the finite hierarchy boundary

Date: 2026-11-17 UTC. Author: /root/joint_current.
Identifier: **SPB27**, version 1.
Status: complete observation identities; separate audit requested.
There is no native propagation or target closure claim.

The localized scale production in SSC27 is exactly a loss at another
Student observation profile, including its own optimizer refit. The
whole shrinking Student channel also has an explicit positive mixture
over these profiles. This identifies the rare broad-noise component
responsible for the bare coarse floor and makes the endpoint cost of
a proposed telescoping hierarchy explicit.

## 1. Same law and exact profile normalizations

Keep one unchanged actual physical prior and square-integrable target G.
Use the ordinary affine predictor class a(Y)+b_G(Y) dot V from ZAF/ARS,
with legal optimizers at each positive width. The noise is independent
of the physical prior. Its observed spatial dimension is d, and

    k_(b,epsilon)(r)=c_(d,b) epsilon^(b-d)
                                (epsilon^2+|r|^2)^(-b/2),
    b>d, beta=b-d,
    c_(d,b)=Gamma(b/2)/[pi^(d/2) Gamma((b-d)/2)].

This normalization follows by the polar-coordinate beta integral.
The only recurrence needed below is

    c_(d,b+2)/c_(d,b)=b/beta.                         (SPB1)

At a fixed epsilon, let mu_b be the joint physical/observation law,
F_b its own affine predictor, e_b=G-F_b, and R_b=E_b e_b^2.
All profile laws have the SAME physical marginal; they differ only
in the declared independent observation. They are not physical reset
populations. The parameter b is held fixed in each scale derivative.

Put chi=epsilon^2/(epsilon^2+|Y-X|^2). Then exactly

    chi k_(b,epsilon)=(beta/b) k_(b+2,epsilon),       (SPB2)
    chi^2 k_(b,epsilon)
      =[beta(beta+2)/(b(b+2))] k_(b+4,epsilon).       (SPB3)

More generally, for every integer n>=0,

    chi^n k_(b,epsilon)
       =[(beta/2)_n/(b/2)_n] k_(b+2n,epsilon),        (SPB4)

where (a)_n=a(a+1)...(a+n-1) and (a)_0=1.
These are pointwise identities of normalized kernels, not comparisons
requiring a density for the actual spatial law.

## 2. The localized residual includes an exact profile refit

For any two profiles for which the current predictor is integrable,
orthogonality under the INCOMING profile gives

    E_(b+2)(G-F_b)^2
       =R_(b+2)+E_(b+2)(F_b-F_(b+2))^2.             (SPB5)

The cross term vanishes because F_b-F_(b+2) is still affine in V
at each output. It is legal here: SPB2 implies
k_(b+2)<=b/beta k_b, so F_b is square-integrable under mu_(b+2).
The same argument applies to profile b+4 by SPB3.

With z=-log epsilon, SSC27's exact envelope therefore becomes

    BOX:
    partial_z R_b
       =beta [R_(b+2)-R_b+D_(b,b+2)],
    D_(b,b+2)=E_(b+2)(F_b-F_(b+2))^2 >=0.           (SPB6)

In particular the negative localized term in the reverse moving-noise
ledger is a literal incoming-profile loss, not just its own risk.
For the further retained term in SSC12 one has

    b E_b[e_b^2 chi^2]
      =beta(beta+2)/(b+2)
          [R_(b+4)+E_(b+4)(F_b-F_(b+4))^2].         (SPB7)

The fixed-law profile refit is mathematically distinct from ZAF's
external renewal refit. If an actual source (B-nu)/h is present, its
full current/incoming-prior term remains in addition to SPB6--7.

The score square can also be written exactly as

    E_b[e_b^2 |grad log k_(b,epsilon)|^2]
      =(b beta/epsilon^2)
        [E_(b+2)e_b^2-(beta+2)/(b+2) E_(b+4)e_b^2]. (SPB8)

The bracket is nonnegative because it equals the original expectation
of e_b^2 chi(1-chi), with the positive normalizing factor removed.
The predictors in both expectations on the right remain F_b until
the explicit refit SPB5 is performed. Replacing them without that
refit changes the identity.

## 3. Exact positive mixture for the entire shrinking channel

Fix a base width epsilon_0>0 and put epsilon=epsilon_0 exp(-z), z>=0.
For n>=0 define

    pi_n(z)=(beta/2)_n/n! * exp(-beta z)
                              [1-exp(-2z)]^n.       (SPB9)

These coefficients are nonnegative and sum to one. The binomial
series gives the EXACT kernel identity

    BOX:
    k_(b,epsilon_0 exp(-z))
        =sum_(n>=0) pi_n(z) k_(b+2n,epsilon_0).     (SPB10)

To check it, first scale epsilon_0 to one. SPB1 gives
c_(d,b+2n)/c_(d,b)=(b/2)_n/(beta/2)_n. Therefore the series in SPB10
is

    c_(d,b) exp(-beta z)(1+|r|^2)^(-b/2)
       sum_n (b/2)_n/n!
          [(1-exp(-2z))/(1+|r|^2)]^n

    =c_(d,b) exp(-beta z)
                       [exp(-2z)+|r|^2]^(-b/2),

which is the left side. Its total mass is one; alternatively
sum pi_n=exp(-beta z)[exp(-2z)]^(-beta/2)=1 directly.

The pi_n are the distribution of the nonexplosive pure-birth chain
starting at n=0 with rates

    lambda_n=beta+2n.

Indeed, with pi_(-1)=0,

    pi_n'=lambda_(n-1)pi_(n-1)-lambda_n pi_n.         (SPB11)

The sum of inverse rates diverges, and the explicit normalized law
also verifies nonexplosion. At each finite z,

    E N_z=(beta/2)[exp(2z)-1].                       (SPB12)

This is an auxiliary observation mixture. It is not a physical jump
count, a kinetic source age, or a change of the physical path law.
Its geometric tails at each fixed z justify finite-rate weighted
sums in the displayed derivative identities.

## 4. Exact mixture risk and the origin of the coarse floor

Let F_mix be the affine predictor for the unrevealed mixture channel
in SPB10. Let F_n and R_n use the individual profile
k_(b+2n,epsilon_0). Conditional affine orthogonality and Tonelli give

    BOX:
    R_mix=sum_n pi_n R_n
               +sum_n pi_n E_n(F_mix-F_n)^2.        (SPB13)

Every term is at the SAME physical prior. Revealing N would permit
the separate predictors F_n, hence its risk is the first sum. The
second sum is exactly the additional refit cost when N is latent.
No profile label has been silently revealed to obtain R_mix.

For z>0 each pi_n>0, so pi_n E_n F_mix^2<=E_mix F_mix^2 ensures the
required integrability for every finite n. Orthogonality gives the
individual decomposition, and nonnegative summation proves SPB13.
The formula at z=0 is immediate. Bounded G gives a uniform bound
R_n<=E G^2 (and R_n<=1/4 for probability laws and 0<=G<=1), so the
ordinary mixture sums are finite.

Since pi_0=exp(-beta z), SPB13 yields

    R_(b,epsilon)>= (epsilon/epsilon_0)^beta
                                      R_(b,epsilon_0). (SPB14)

Thus SSC4's coarse floor is carried by a specific broad-noise
component of the finer Student observation, of mass
(epsilon/epsilon_0)^beta. It need not describe any unblurred spatial
overlap. SSC14--15's two-atom product example shows that this
polynomial order is sharp. This interpretation identifies the
mathematical origin of that bound without downgrading it.

## 5. A finite telescoping hierarchy and its exact boundary

At one common width epsilon=exp(-z), put b_n=b+2n,
beta_n=beta+2n and

    D_n=E_(b_(n+1),epsilon)
                (F_(b_n,epsilon)-F_(b_(n+1),epsilon))^2.

For each FINITE integer N, define the unnormalized potential

    H_N(z)=sum_(n=0)^N R_(b_n,epsilon)/beta_n.

Applying SPB6 to each term gives exactly

    BOX:
    partial_z H_N
       =R_(b_(N+1),epsilon)-R_(b,epsilon)
                               +sum_(n=0)^N D_n.    (SPB15)

Both endpoint risks and every nonnegative refit are retained. In
particular one must not describe the right side as a telescoping
zero, or discard the upper-profile endpoint with an unfavorable
sign after changing direction of differentiation.

The total coefficient mass is

    W_N=sum_(n=0)^N 1/(beta+2n)
                         =(1/2)log(N+1)+O_beta(1).  (SPB16)

Consequently bounded individual risks alone do not make H_N uniformly
bounded as N tends to infinity. Normalizing by W_N creates a genuine
finite probability weighting but also divides the two endpoint terms
in SPB15 by W_N. A native integrated classifier may supply additional
risk information in a particular parameter range; such a bound has
to be proved for these EXACT changing profiles and weights. Likewise
physical pressure/collision constants for b_n cannot be called uniform
in n merely because the algebraic profile recurrence is exact.

For comparison, truncating the genuine mixture weights in SPB11
retains the mass flux

    d/dz sum_(n=0)^N pi_n=-lambda_N pi_N.            (SPB17)

The flux tends to zero for each fixed z as N tends to infinity,
but that is not a uniform assertion on a growing fine-scale window.
SPB12 displays the increasingly large relevant profile indices.

## 6. Scope and next mathematical test

SPB6--8 permit the localized negative term in SSC's moving-noise
ledger to be kept as an ACTUAL incoming-profile risk plus refit.
SPB10--14 explain exactly why a Student observation can retain a
coarse risk even when its nominal width is small. SPB15--17 record
the finite hierarchy boundary and the divergent coefficient mass.

The next test is a complete same-physical-law pressure inequality
that couples adjacent profile risks/refits to the retained physical
feature work and closes with both coarse and fine faces. A formal
telescoping of the observation derivative does not supply that
inequality. No original-parent source, physical receiving tail,
birth record or changing-observation derivative is omitted here.

Exact dependencies:

- SSC27 v1, joint_current_student_scale_and_projected_pressure.md,
  7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90: exact scale envelope,
  noise-core score square and complete moving-noise ledger.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9, and ARS26 v2,
  1d6a1b228045c2575974a15936762c43e79e1c7d: fixed-scale affine
  legality and the underlying normal equations.

The parent and author independently noticed the chi^2 recurrence
and the pure-birth profile generator after SSC. The explicit
negative-binomial mixture, exact latent-profile risk/refit split,
and finite hierarchy boundaries are derived above in full. These
are auxiliary observation identities, with no novelty claim for
the general Student mixture or quadratic-projection principle.

The original target remains unresolved. Fixed project window:
2026-11-17 08:04:46--18:04:46 UTC.
