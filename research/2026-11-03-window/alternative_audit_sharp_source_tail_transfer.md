# Independent audit of the sharp source-tail current criterion

Date: 3 November 2026. Reviewer: `/root/alternative_mechanism`.
Candidate read completely:
`root_sharp_source_tail_current_transfer_criterion.md`,
Git blob `34346b4d80a03224996ecd5e4827865aa3540617`.

Verdict: **NO_GAP_FOUND** in STT1--8's exact fixed-positive-copy,
conservative, linear-age scope, including the scalar actual-law necessity
and its fixed smooth initial-density extension. This is a written
mathematical reconstruction, not formal verification or a target proof.

## 1. Source and moment premises

A genuine deterministic finite source channel in a full stable row is
dominated by the structural stable upper measure. For every beta<sigma,
the source beta moment at infinity is finite; near zero its probability
mass suffices. Thus the weighted-LVM source POSTterm really has the
moment needed by the selected beta<sigma/2. No first moment is required.

For necessity the same density can be embedded in a constant row by
choosing its amplitude above the fixed source domination constant.
This keeps one actual original full row and a genuine finite subchannel.
All remaining marks are retained. The assertion is for each fixed source
and fixed admissible structural data; it does not claim one uniform
constant over all unspecified source densities.

## 2. Exact weak-tail equivalence

For R=|W| the layer-cake formula gives

    E min(eta^2 R^2,1)
           =2eta^2 int_0^(1/eta) r P(R>r)dr.

This expression already includes the capped tail mass; no additional
tail term is missing. The lower bound by P(R>1/eta), after division by
eta, proves the converse implication from the small truncated second
moment to rP(R>r)->0. The forward implication is the ordinary Cesaro
argument, since rP(R>r) is locally integrable near zero. Restricting the
independent exponential S to [1,2] gives the lower comparison with
A_eta, while E max(1,S^2)<infinity gives the upper comparison. Thus STT5
is an equivalence, not merely a sufficient integrability condition.

The source example with density comparable to r^(-2)/log r has tail
comparable to 1/(r log r), so the criterion holds while its first moment
diverges. Its ratio to the stable density is bounded for sigma<=1.

## 3. Uniform actual-law sufficiency

I reconstructed STT6 directly from the two ingredients already audited
in CST/SFE. Even source averaging costs
E min(u^2|W|^2/ell^2,1), while the two actual focal-future comparisons
cost C u^(1+sigma)ell^(-sigma). The incoming velocity cancels in their
ballistic difference, and the immutable initial label remains the same
in both actual PREhistory disintegrations. Exponential age averaging
therefore gives precisely STT6; the seed makes its initial difference
zero exactly.

On a fixed copy rectangle the blur ell is bounded above and below by
positive constants. Hence changing ell only changes the comparison
constants in A_eta. The perspective Lipschitz estimate and the
original-density posterior mismatch bound pay all reaction terms by
the SAME joint colored variation. Applying the complete four-face
identity gives STT8, including the factor eta^(-1).

Weighted LVM is applied at each fixed eta before removing its output
cutoff. Its nonuniform existence constant is not inserted into STT8.
This ordering is lawful and does not assert a global first velocity
moment. For sigma>1 the source's stable tail directly gives
A_eta<=C eta^sigma, so the stated coarse rate eta^(sigma-1) follows.

## 4. Exact additive source population and uniform sensitivity

For the scalar additive constant-row law, split its Poisson jump measure
into the finite designated source and the independent nonnegative
remainder. Source compensation inserts exactly one distinguished actual
mark while all other increments preserve their original law. Its shift
of terminal position is uW. This proves STT9, including the finite-lag
upper limit and the equilibrium seed, on the genuine event measure.

For t>=T/2 and eta<T/4, the interval [eta,2eta] is contained in the
available lag interval. Restriction to that interval and the exponential
comparison prove A_eta(t)>=c A_eta. No uniform lower estimate at t=0
is needed or asserted.

I also checked the nondegeneracy of D_(t,tau)(z), uniformly in the compact
positive scale interval. The scalar stable density is a positive mixture
of centered Gaussians. The subordinator construction and its finite
negative moments are given in Section 2 of
`root_audit_centered_age_fan_and_forecasts.md`, which I read for this
audit. At every nonzero positive x the Gaussian derivatives are strictly
negative; differentiation under the mixture is justified by those
negative moments. Thus the stable density is strictly decreasing in |x|,
and its derivative at the fixed anchor separation is strictly negative.

The two-anchor posterior is therefore below 1/2 at negative x and above
1/2 at positive x. Its derivative at zero is strictly positive. Uniform
relative first and second derivative bounds make D(z)/z^2 converge
uniformly to int p|b'|^2 as z->0. This limit is continuous and positive
on the compact scale interval, hence bounded below uniformly. For large
positive z, restricting x to a fixed negative interval gives a uniformly
positive posterior separation; reflection handles negative z. On the
remaining compact z annuli, the interval (-z,0) proves D(z)>0, and
continuity supplies a uniform lower bound. These arguments establish
both sides of STT11 without a source-tail regular-variation assumption.

## 5. The refitting estimate has the needed relative order

Source domination gives Gamma_u(z)<=C u^sigma|z|^(-1-sigma). Evenness
then lets the absolute second-difference stable-copy estimate be used
pointwise. The small-z integral uses the relative Hessian bound; the
large-z convolution has the same tail exponent as the copy and is
bounded by its positive density. Equality of the two exponents causes
no logarithmic loss. Consequently the pointwise relative error really
is O(eta^sigma), uniformly on the fixed rectangle.

Separately, the W^(2,1) estimate bounds the L1 difference by A_eta(t).
For e=Q_bar-b P_bar, these are exactly

    |e|<=C eta^sigma p,   int |e|<=C A_eta(t).

Since P_bar>=p/2 for small eta, their product gives

    int e^2/P_bar<=C eta^sigma A_eta(t),

and the ordinary-p posterior square is at most twice this quantity.
This is o(A_eta(t)) at every sigma>0, even for highly irregular source
tails. Replacing it by an isolated O(eta^(2sigma)) estimate would not
justify the necessity claim in the full range; the note does not make
that replacement.

The exact tangent identity is also correctly normalized. Self-adjoint
convolution by the even probability K gives

    int [2b(q*K-q)-b^2(p*K-p)]
       =-int p(x)int |b(x+z)-b(x)|^2 K(dz)dx.

Adding the positive perspective remainder yields STT16 with no extra
factor two. The actual posterior mismatch in the reaction is under p,
and is precisely the R_orig bounded above.

## 6. Four faces, necessity, and smooth initial data

Every face of d_eta is O(lambda_0 A_eta), with the initial face exactly
zero. The positive reaction debit on the fixed subrectangle t>=T/2 is
at least c lambda_0 A_eta/eta. The refitting subtraction is smaller by
eta^sigma and all face errors are smaller by eta. Thus the two-sided
comparison STT19 follows uniformly for all sufficiently small eta.
It remains valid even if A_eta/eta oscillates or diverges. Its vanishing
is therefore equivalent to the weak-tail condition, as stated.

For the smooth initial extension, take two disjoint translates of one
even unimodal compact smooth spatial bump, and the same independent
even unimodal compact smooth velocity bump in both colors. The label
is then an initial-measurable function and the combined phase density
is fixed, smooth and compactly supported. At later time the common
spatial density is the stable density convolved with the spatial bump
and the t-scaled velocity bump. A centered interval convolution has
derivative g(x+r)-g(x-r)<0 for x>0; positive layer-cake mixtures of
these intervals preserve strict unimodality. The compact supports and
the fixed positive stable scale preserve all relative derivative and
tail bounds uniformly in t. The source-cohort identity is unchanged.
Thus the same sensitivity and necessity arguments do apply to this
smooth start, including at t=0 because the copy floor stays positive.

## 7. Scope retained

The criterion is sharp for transfer of the conservative LINEAR age
current at one fixed positive-copy rectangle. It supplies neither a
favorable sign for the ordinary current nor a nonlinear age-population
identification. True killing would add the weighted POST-age death
terms. The lower copy horizon is fixed throughout; a fine-copy limit
still requires a priced diagonal. The scalar additive calibration is
not a classical counterexample to the target Holder estimate.
