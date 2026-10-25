# Independent audit of the balanced sector, cutoff, and outgoing estimates

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

CANDIDATE_VERSION: `balanced_sector_and_cutoff_20261025c.md`, initially
Git blob `613060cdd23d2ce3a80c591c1ff62a390b7e8e75`; the clarified version
reviewed here is blob `368074aafba130290435b04216d8bf0380c440c8`, SHA-256
`4c739906f1377ef5533df8cd161ec0116a815b7b0c18797e471dcfadfa14e619`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the author,
assigned to reconstruct BSC1--BSC6 before the balanced-class theorem audit.
Read the complete source, inspected ARI2's actual balanced-shell profile,
and checked primary-source Lemmas 4.9--4.11 against the local extraction of
Imbert--Silvestre arXiv:1608.07571v3. No additional agent or numerical/formal
certificate was used. The reviewer did not edit the source or checkpoint.

SCOPE_CHECKED_AND_NOT_CHECKED: the sector bound, balance/coercivity identity,
localized energy and truncation estimates, the antisymmetric-moment shell
example, and all BSC6 bounds for every 0<sigma<2. These auxiliary estimates
do not alone establish the original regularity target or a complete
substitution into another theorem.

VERDICT: **NO_GAP_FOUND** in the clarified auxiliary source.

ISSUE AND REPAIR: without balance, for arbitrary H^(sigma/2) input and
merely measurable base coefficients, the individual distributions Lf and
L(phi f) are not supplied by the outgoing upper bound alone. The original
commutator wording needed this distinction. The revised BSC6 expressly
defines the combined commutator by its cancellation formula and smooth
approximation, while using the sector theorem to define its two separate
operators when balance holds. This resolves the domain interpretation;
the displayed commutator estimates themselves require no change.

## 1. Balance and the dyadic sector proof

For compact smooth f,g, the jump product identity is

    L(fg)=f Lg+g Lf+Gamma_K(f,g).

The cross increments are absolutely integrable since sigma<2. Integrating
and using distributional balance gives
E(f,g)+E(g,f)=integral Gamma_K(f,g), with the stated sign. In particular
E(f,f)=(1/2)integral Gamma_K(f,f); the lower stable bound supplies
homogeneous coercivity. For Schwartz functions, compact cutoff limits are
justified by the stable upper bound and their decaying derivatives.

For a dyadic block f_j, evenness gives

    L f_j(v)=(1/2) integral delta_w^2 f_j(v) k(v,w)|w|^(-d-sigma)dw.

Minkowski and the second-difference Fourier multiplier bound yield
||L f_j||_2<=C Lambda 2^(sigma j)||f_j||_2. If j<=k, this immediately
has the normalized off-diagonal decay 2^(-sigma(k-j)/2).

For j>=k, let m=j-k and split the mixed increment integral at 2^(-j)
and 2^(-k). The three regions give, after combining comparable terms,

    integral_0^infinity min(2^j r,1)min(2^k r,1)r^(-1-sigma)dr
      <= C 2^(sigma k)                         if sigma<1,
      <= C(1+m)2^k                             if sigma=1,
      <= C 2^((sigma-1)j+k)                     if sigma>1.

Dividing by 2^(sigma(j+k)/2) gives exactly the three decays displayed in
BSC3. Balance permits the exchange
E(f_j,g_k)=integral Gamma_K(f_j,g_k)-E(g_k,f_j), so the reverse ordering
has the same summable bound, with exponent
min(sigma/2,1-sigma/2)>0. Discrete convolution on l2 and the homogeneous
Littlewood--Paley identity prove the stated sector estimate.

Finite sums suffice initially. For Schwartz functions, the high-frequency
tails decay rapidly and the low-frequency operator tails are summable
because of 2^(sigma j). Equivalently, convergence of the partial sums in
L2 and H2, with the even second-difference operator estimate, identifies
their operator limit with Lf in L2. This justifies passage to the original
form, not only a newly defined dyadic form. Completion then gives the
claimed continuous form on the homogeneous energy completion (with the
usual zero-seminorm quotient) and on inhomogeneous H^(sigma/2). No base
coefficient derivative enters any step.

## 2. Localized energy and truncation

Expanding L(u eta) gives the exact identity

    E(u,u eta^2)-E(u eta,u eta)
      =integral u^2 eta L eta
          +integral integral u eta delta_w u delta_w eta K.

For A=integral eta(v)^2|delta_w u|^2 K, Young bounds the cross term by
delta A+(4delta)^(-1)R. The algebra

    eta(v)delta_w u=delta_w(u eta)-u(v+w)delta_w eta

gives A<=2 integral Gamma_K(u eta,u eta)+2R'. The stable upper bound
pays both R and R' by the same weighted u^2 integral after changing
variables in R'. Balance gives the positive coefficient 1/2 in
E(u eta,u eta); delta=1/16 leaves at least 3/8 before reducing to the
claimed 1/4. The remaining errors are precisely bounded by C integral
u^2 W_eta.

Evenness bounds L eta by its second differences at small increments and
its supremum at large increments. Outside a fixed enlarged support ball,
the square-cutoff-increment weight decays as |v|^(-d-sigma), so W_eta is
integrable. Only bounded exterior u values are needed in this term.

For u=(f-k)_+ and a=min(f,k), every base point with u>0 has a=k and
a(v+w)-a(v)<=0. Thus -integral (La)u eta^2>=0, proving BSC4.2 with the
correct orientation. Smooth convex approximations, local Lipschitz
square-increment control, the sector bound, and stable-tail domination
justify the energy truncation. The kinetic chain rule and integration by
parts produce the stated transport-cutoff term in BSC4.3, with the initial
energy retained unless the time cutoff removes it. No adjoint cutoff
operator is introduced.

## 3. The antisymmetric first-moment example

ARI2 chooses an even q supported on [1,2] in absolute value, positive on
the inner subannulus and negative on the outer one, with zero integral
against (1-cos r)|r|^(-1-sigma). The outgoing first moment is zero.
Expanding the incoming cos(n(v+w)) term gives

    integral w[K(v,v+w)-K(v+w,v)]dw
       =epsilon n^(sigma-1)sin(nv)
                    integral r sin r q(r)|r|^(-1-sigma)dr.

The last integral is positive. Indeed its ratio to the balancing weight
is r cot(r/2), strictly decreasing on [1,2], so the positive inner piece
has a strictly larger weighted ratio than the negative outer piece.
For sigma>1 the prefactor grows with n. For sigma=1, disjoint shell
frequencies n_j=M4^j and v=2pi/(3M) give sin(n_jv)=sqrt(3)/2 for every
j, so the contributions add linearly. Choosing M large places v in the
required interior and all shells inside the integration radius. The
pointwise stable bounds remain uniform because the shells are disjoint.
Thus first-moment cancellation is genuinely not supplied by exact balance.

## 4. Outgoing C2 source estimate and combined commutator

The outgoing C2 bound follows from

    |L phi| <= (Lambda/2) integral_(|w|<1)
                    ||D^2 phi||_infinity |w|^2 |w|^(-d-sigma)dw
              +2 Lambda ||phi||_infinity
                    integral_(|w|>=1)|w|^(-d-sigma)dw.

It gives |E(phi,g)|<=C Lambda ||phi||_(C_b^2)||g||_1. Primary Lemma 4.9
has precisely E(phi,g), not E(g,phi), on its left. Its extra nonnegative
terms can therefore be added without needing any adjoint smooth-test
bound. This orientation check is material.

For the local commutator, the far/near decomposition is exact. Adding
its h1 and h2 cancels the f(v)L_(<r)phi correction and leaves
integral f(v+w)(phi(v+w)-phi(v))K, the combined cutoff commutator.
The near term vanishes outside E=D+B_r. Whenever its cutoff increment
is nonzero, one endpoint is in D and the other within distance r, so
both are in E, hence in Omega. Cauchy--Schwarz therefore gives the
displayed L2 estimate by the local fractional seminorm. The remaining
term f L_(<r)phi is controlled by ||f||_(L2(Omega)); its operator bound
is uniform in r by splitting at radius 1. This proves the last BSC6.2
bound with no hidden inverse power of r.

For h1, outside D a nonzero integrand requires v+w in D, so its jump
length is at least max(r,dist(v,D)). The outgoing tail integral gives
the first pointwise bound, since max(r,distance) and r+distance are
comparable. Outside Omega, h1 depends only on f restricted to D.
Both row and column integrals of that separated stable kernel are
bounded by C Lambda r^(-sigma), so the Schur test gives exactly the
second BSC6.2 bound.

Approximate f on a neighborhood whose closure contains E and remains
inside Omega, retaining it outside a larger such neighborhood. The
near estimate yields L2 convergence; the far part is an absolutely
defined integral and converges by the separated-kernel Schur estimate.
This proves a unique combined distribution without separately defining
Lf on the entire rough space. Under balance, the sector extension also
defines the separate terms and identifies their difference with this
limit. For sigma<1, |delta_w phi| is integrable against the jump kernel
near zero, and a direct row/column Schur estimate gives the stated
L2-only alternative. The revised interpretation is therefore consistent
in both balanced and merely outgoing-even settings.

## Consequence and limitation

All BSC estimates are valid with structural constants in their stated
spaces. The all-order theorem uses the sector/coercivity statement and
the outgoing smooth-test bound; its direct truncation route does not
need the commutator as an additional hypothesis. No source first-moment
condition is being inferred, and BSC alone is not a complete regularity
proof. The revised combined-distribution wording resolves the only
domain precision identified in this auxiliary review.
