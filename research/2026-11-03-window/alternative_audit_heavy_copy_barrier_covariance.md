# Independent audit: heavy-copy barrier, scalar covariance, and observed L2 bound

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND in the stated original-law and scalar covariance scopes.**

Read completely: HBC,
`root_heavy_copy_barrier_and_scalar_covariance.md`,
`4f19565f5a4abd27e15548aa88d5fdd66694fb47`, and its stated
PWC compensated-integrability interface,
`pairing_weighted_observation_integrability.md`,
`9208fdbdd2c10f43943f8b669967caa2e50cf725`.
PSD's kernel, focal, and source proof was independently rederived
by this auditor as its author; the HBC barrier below is a distinct
argument.

Primary source independently opened during this audit:
Denis Serre, arXiv:1803.02641v3, Theorem 2.2, printed page 6,
<https://arxiv.org/pdf/1803.02641>.
The actual fetched PDF identifies version 3 dated 7 May 2018.
The theorem admits an integrable positive symmetric matrix with
finite measure divergence and finite normal trace. In ambient
dimension two its determinant integral is bounded by a constant
times the square of the total divergence-plus-boundary variation.
The following whole-space use pays the cutoff and time faces.

## 1. Uniform original-row forcing of the smooth excursion test

At a zero of A_r, a fixed positive-volume portion of marks in B_r
moves the scalar projection outside the doubled zero interval. The
lower floor supplies c r^(-sigma), while every remaining increment
has nonnegative test value. This argument is uniform in the center,
direction and receiver.

The nearby comparison correctly holds the ROW FIXED while shifting
the test's scalar coordinate. Its second-difference difference is
bounded by the third derivative at |w|<=r and by the first derivative
at larger marks; integration gives C times scalar displacement times
r^(-1-sigma). No derivative or continuity of the original row enters.
Outside the resulting fixed neighborhood, phi has a strictly positive
minimum. The global C r^(-sigma) generator bound then proves
L A_r>=c r^(-sigma)-C r^(-sigma)A_r everywhere.

## 2. Product cross term and the direct ODE

The exact product formula contains the full integral of Delta f
Delta A_r, with no factor one half. Its three mark regions have the
claimed bounds:

- |w|<=r uses both first increments and gives epsilon_u r^(-sigma)f;
- r<|w|<=ell/u gives (u/ell) times the radial integral of q^(-sigma);
- |w|>ell/u uses the positive shifted kernels, the radial stable
  upper measure and PSD's ABSOLUTE second-difference bound.

In the far region, removing the actual coefficient by its upper
bound before symmetrizing the radial measure is legitimate. It does
not assume first differences are absolutely integrable at sigma>=1.
The resulting small factors are epsilon^sigma, epsilon log(1/epsilon)
with the harmless added epsilon, and epsilon in the three order
regimes. They tend to zero at every fixed sigma>0.

The A_r Lf term is bounded below by
-C epsilon^sigma r^(-sigma)f A_r. Thus the forcing term survives for
one sufficiently small structural epsilon. For the actual expectations
D(s) and P(s), the focal variables remove the unbounded transport
before Dynkin is applied. The joint bounded test has an integrable
bounded generator, so its expectation is absolutely continuous without
an initial velocity moment.

Solving D'>=c r^(-sigma)P-C r^(-sigma)D, keeping the nonnegative
initial D, and using the relative focal bound P(s)>=e^(-A_h)P(t)
gives exactly the displayed tail. The quantities h r^(-sigma) and
h^(1+sigma)ell^(-sigma) are uniformly small for
h=epsilon ell/r and r>=ell^(1/(1+sigma)). This proves the pointwise
posterior result by a route independent of the source count argument.
The countable dense minimizer construction is sufficient for the
posterior robust infimum and its common exceptional output set.

## 3. Scalar weight algebra is exact and dimension-specific

For w(v)=(1+v^2)^(-1), the weighted probability has finite moments
because w, vw and v^2w are bounded. Its own mean c obeys
1+c^2<=1/A, where A is the original expectation of w. Also

 w(v)(v-c)^2 >=min(1,(v-c)^2)/[4(1+c^2)].

After integration and division by A this gives Var_w>=D/4. All
constants, including the factor four, are correct. The result does
not require a lower bound for A. The scalar identity is crucial;
transverse large velocity in higher dimension would invalidate this
argument for a tested scalar projection under the radial weight.
HBC explicitly does not make that extension.

## 4. Physical tensor, absolute divergence, and Serre application

In d=1 the displayed tensor is positive and its trace is EXACTLY
the ordinary observed spatial density. Thus its whole spacetime
trace mass is the retained interval length. The physical flux of
w(V) is Vw(V), and the physical flux of Vw(V) is V^2w(V); these are
the matrix's actual entries. Its interior divergence is therefore
the original generator of w and Vw, each convolved only in position.
Both velocity tests have bounded first two derivatives and bounded
values, so the even stable upper row gives a uniform absolute
generator bound. No bounded relative source is asserted or needed.

Extension by zero retains the two true time-face first columns.
Their total variations are bounded by the fixed norms of w and vw.
The whole-space spatial cutoff costs at most C/R times the tensor's
integrable trace mass. It tends to zero, and the normal trace on a
larger enclosing domain vanishes after cutoff. This checks every
hypothesis of the independently opened primary theorem.

Its two-dimensional determinant estimate gives a uniform bound for
integral det A_ell. The determinant identity
rho_w,ell^2 times the weighted covariance, together with the newly
proved covariance floor, yields integral rho_w,ell^2<=C/Psi_sigma(ell).
There is no nonlinear zero-observation passage in this step.

## 5. Retained limitations

The pointwise posterior floor is an ordinary positive-noise property.
The L2 consequence is scalar and uses this particular fixed positive
weight. It remains scale dependent: 1/ell at low order,
1/[ell log(1/ell)] at order one, and 1/ell^(2/(1+sigma))
at higher order. It is not a uniform occupation density theorem or
an EWR copied-velocity current identity. The unblurred graph and
unrestricted Holder target remain unresolved.
