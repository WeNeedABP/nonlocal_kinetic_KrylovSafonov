# Independent audit of the binary Dini commutator

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_binary_dini_commutator.md`, blob
`194f213fa829d6d1ce9edbb10fbb0aae07b642ec`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent full read and direct
reconstruction of BDC1--BDC6. LDB, the final logarithmic-noise extension,
the complete scalar smoothing proof, and AE's score-extraction argument
were read. The constant-reference theorem cited by AE was reopened in
the primary paper. No numerical experiment or formal proof assistant
was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The same-smoother transfer of the
weighted logarithmic subcoupling budget after actual bounded-velocity
killing; second relative velocity derivative; exact binary covariance
payment; physical-time/scale uncertainty balance including atomic
killing; and the vanishing microscopic energy tail. The SCL2.1
failure-law input and its upstream construction remain imported. This
audit does not establish occupation entropy, communication, a signed
reveal-current bound, or the unrestricted Holder target.

**VERDICT: NO_GAP_FOUND** within this scope.

## Frozen dependencies and analytic scope

The reconstructed sources were:

- LDB `77bbb229a15e1a8fba87e97ccff2d449c7209c28`.
- Final LDN (called LNE in BDC) `4edb8c5cea96a4e51bebc82d3a9669dc273392f8`.
- SCL local source `de7dff72cb0deac73607ac114d288059704ab65a`,
  for the exact weighted all-subcouplings interface.
- `scalar_entropy.md` (SE), GitHub blob
  `b38f928464bd6784d3904bd2f47507a0cd29cb7c` at repository commit
  `f0facf83758920f6cf2fb3cba366c25200ba59b2`.
- `angular_entropy.md` (AE), local blob
  `6441660c3b506df4503f8509e0ca49e9f675e799`, especially AE4.2.

The only external kernel input is the constant isotropic kinetic
logarithmic gradient bound in Hou--Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, Theorem 1.1 and Remark 1.3,
[arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2).
Its time-homogeneous constant-kernel case supplies the extracted
reference density. No proposed time-inhomogeneous extension in that
paper is used, and no estimate for the actual rough-coefficient law
is inferred from this reference.

## The actual observation and the weighted input

The Fourier multiplier `exp(-Phi_h)` is a convolution operator.
At each fixed physical time it is exactly the observation
`(X,V)+Y_h`, where the auxiliary noise is independent of the complete
original tagged state and history. It does not transport the prior
by `hV`.

Setting the velocity frequency to zero gives

    Phi_h(xi,0)
      = c c_(d,sigma) |xi|^sigma h^(sigma+1)
                                      /[(sigma+1)(sigma+2)].

Thus its spatial coordinate is precisely an independent isotropic
stable noise at scale `a_* h^(1+1/sigma)`. The logarithmic-noise
extension applies. The fixed factor `a_*` is absorbed into the
noise variable, and the power-scale substitution multiplies the
Dini integral by `1/(1+1/sigma)`. Extra noisy velocity information
can only reduce expected posterior variance. This proves the
displayed `D_h/h` integrability for the same triangular smoother.

For the SCL application, while `t<tau` before the first exit from
`|V|<B`, one has `W(V_t)>=(1+B)^(-d-sigma)`. Therefore the
alive unweighted tagged occupations are dominated by that constant
times the original weighted occupations. This is exactly the LDB
domination condition. Actual stopping supplies a forward equation;
conditioning on an entire future survival event would not supply
that equation and is not done here.

## Second score and the binary covariance bound

Let `g_half` have exponent `Phi_h/2`. Apply AE's extraction with
coefficient `c/2`: the retained constant kinetic exponent on
`[0,h/2]` has coefficient `c/4`. The reference score, and then
convolution with the remaining independent noise, give

    |partial_(v_j) g_half| <= C h^(-1/sigma) g_half.

The SE derivative-L1 facts justify differentiating the convolution
with one derivative on each factor:

    partial_(v_i v_j) g_h
      = (partial_(v_i) g_half)*(partial_(v_j) g_half).

Taking absolute values under this convolution proves BDC2.1 for the
same `g_h=g_half*g_half`. No differentiation of an inequality is
involved. Convolution with a nonnegative finite measure preserves
both first and second relative derivative estimates.

Where the alive mass is positive, `p_h>0`, and `0<=q_h<=p_h`.
The quotient rule yields BDC2.2 with constants independent of the
measure or its density. The bounded range of the posterior and the
second derivative bound imply

    |delta_w^2 b_h| <= C min(1,|w|^2 h^(-2/sigma)).

Splitting the radial integral at `h^(1/sigma)` gives `C/h`:
the inner part is
`h^(-2/sigma) int_0^(h^(1/sigma)) r^(1-sigma) dr`,
and the outer part is
`int_(h^(1/sigma))^infinity r^(-1-sigma) dr`.
Both are finite for exactly `0<sigma<2` and have that scaling.

For a fixed observation, binary conditioning gives exactly

    Cov(I,k-c)=b_h(1-b_h)(k_(1,h)-k_(0,h)).

The conditional branch means remain in `[lambda,Lambda]`, so
`|e_h|<=(Lambda-lambda)b_h(1-b_h)`. Null branches can be assigned
any value in that interval. Convolution ratios give jointly
measurable versions without requiring a Markov representation of
the history-dependent coefficient. Evenness in w is preserved.

Combining this bound with the centered second difference gives
`|E_h(t)|<=C D_h(t)/h`. The absolute scale integral is finite,
and its microscopic tail vanishes for this fixed law by absolute
continuity of the integral. There is no structural uniform tail
rate over a family in this argument.

## Most fragile algebra: exact physical and scale dissipation

Define the coefficient-weighted smoothed densities directly by
convolving `E[1_(t<tau)(k_t(w)-c) delta_(Z_t)]` and its tag-one
version. They are `p_h a_h` and `p_h b_h a_h+p_h e_h`.
The single isotropic transport commutator therefore gives exactly
the two equations displayed in BDC4, before inclusion of the sink.

For `R_h=int q_h^2/p_h`, its perspective derivative is
`2b_h dq_h-b_h^2 dp_h`. At fixed w, move the centered difference
onto these bounded posterior test functions. The main coefficient
term becomes

    int p_h a_h [2 b_h A_w b_h - A_w(b_h^2)].

The bracket equals minus the centered squared difference, and
evenness in w makes its integral exactly `-F_(a,h)`.
No equality of source and receiver values of `a_h` is required.
The covariance term is

    int 2b_h (1/2) delta_w^2(p_h e_h)
      = int p_h e_h delta_w^2 b_h.

It is therefore precisely `E_h`, with the source's factor, not
`2E_h` or `E_h/2`. The common positive generator contributes
`-F_(M_h)`.

For clarity, the exact fixed-h energy identities require a little
more than merely citing SE's integrated Fatou inequality. One can
first truncate increments away from zero. The smoothed p and q
have all derivatives in L1, uniformly in the auxiliary shear
parameter on each compact h interval. Thus the truncated
translation-invariant generators converge in L1 on p and q.
Their bounded-posterior pairings converge. The nonnegative square
integrals increase to the full `F_J`, which proves both
finiteness and the exact identity. For the variable actual term,
the vertical relative derivatives of `b_h` make its square
integral finite, while the uniform L1 derivatives of the
coefficient-weighted convolutions justify the same truncation
limit. The centered covariance term has already been proved
absolutely integrable.

Along the volume-preserving kinetic characteristics, the smoothed
equations have L1 right sides for every fixed positive h, plus
the finite sink. The perspective `q^2/p` is Lipschitz on
`0<=q<=p` with bounded derivatives `(-b^2,2b)` in its interior.
The chain rule follows there and then by regularization/localization
at zero mass. SE's commutator test-cutoff argument handles the
transport without assuming a first velocity moment.

The auxiliary h evolution is common to p and q, so
`partial_h R_h=-F_(B_h)` and
`partial_h D_h=F_(B_h)`. Combining with physical time gives

    (partial_t-partial_h)D_h
      = F_(a,h)+F_(M_h-B_h)-E_h-K_h.

The positive measure `nu_(M_h)-nu_(B_h)` ensures that the second
energy is nonnegative. All signs in BDC4.2 are correct.

## Killing, including atoms

For a stopped actual law, the generator runs until the stop and the
removed state is its actual endpoint. At a jump exit, the stopped
generator includes the jump to `Z_tau`, so the compensating sink
is at that post-jump state. A pre-jump boundary sink would give a
different equation. The tagged exit measures are positive and
their total mass is at most one.

The uncertainty functional is
`D=int p_0 p_1/(p_0+p_1)`. Its derivatives with respect to the two
tagged masses are `b^2` and `(1-b)^2`. Removing either tag
therefore decreases D, by at most the removed mass. For a
continuous sink this gives the stated integral of
`(i-b_h)^2` against the convolved exit measure. At an atom,
linearly interpolate the entire removed tagged measure and
integrate the derivative along that interpolation. The posterior
varies along it; using only its bound in `[0,1]` gives exactly

    0<=K_h(dt)<=kappa_0(dt,all)+kappa_1(dt,all).

This also covers simultaneous removal of both tags. It does not
use one endpoint posterior to differentiate across a jump.

## Zero-scale trace and the rectangle estimate

For almost every fixed physical time, suppose the tag is a
measurable function of the alive phase. Approximate it in L2 of
that finite phase measure by bounded uniformly continuous
functions. Applied to the noisy observation, each such function
has prediction error converging to its original L2 error because
`Y_h->0` in probability. The posterior minimizes squared error.
Letting the approximation error go to zero proves `D_h(t)->0`
without a phase density. The bound `D_h<=1/4` then gives
convergence of its physical-time integral.

Integrating the uncertainty identity on
`[0,T] times [epsilon,H]` contributes the terminal minus initial
time edges and the scale edge
`int_0^T(D_epsilon-D_H)dt`. Drop the nonpositive initial and
upper-scale contributions, bound the terminal term by `H/4`,
and use `int_epsilon^H K_h dh<=H kappa(total)`. The lower-scale
edge vanishes by the preceding trace. This proves BDC5.1,
including its signs and constants. Taking H=1 gives finite total
posterior energy; taking H down to zero gives its vanishing
microscopic tail.

If the tag is not a phase function, the same approximation
argument converges instead to its unsmoothed Bayes variance.
Keeping that physical-time integral as the extra boundary term
is correct.

## Exact remaining limitations

The coefficient may depend arbitrarily on increment, history,
and tag, subject to evenness, the fixed stable bounds, and
predictable measurability. The proof controls its covariance with
this single binary tag. It does not control posterior variation
of all coefficient labels or furnish occupation entropy.

The result is an integrable, law-dependent microscopic scale
budget. It does not show a small total error at a prescribed
macroscopic smoothing scale. No implication from this energy to
communication or elimination of the spatial label is established
in this audit. In particular the signed reveal boundary cannot
be discarded solely because the displayed energy is finite.
The candidate's auxiliary scope is accurate. No material gap or
required repair was found.
