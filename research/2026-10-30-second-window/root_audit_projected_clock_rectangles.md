# Independent audit: actual quadratic clock rectangles and their precise limits

Date: 2026-10-30. Reviewer: `/root`.
Review mode: independent reconstruction of another active worker's written
arguments, using the actual source files. This is mathematical review, not a
formal proof certificate or an audit of a complete target solution.

## Frozen candidate versions

| ID | Source | Git blob SHA1 |
|---|---|---|
| PHR | `clock_projected_hardy_and_telescope_obstruction.md` | `82d33dfdfc3066e424927c2e79c8fabc19fcc841` |
| ABR | `clock_actual_baseline_projected_rectangle.md` | `169f41f65ca49f716217f53082e16bb48071d6ca` |
| GNI | `clock_global_nonconcentration_insufficient.md` | `c61be22b78e657f18d611417c3aa9db6bf6ccfd4` |
| GPR | `clock_point_started_gaussian_rotation_rectangle.md` | `53b8c608caf290997ef2c9a88bc6c4e887d87ae3` |

All paths in this table are in this directory. Every listed file was read in
full. The fragile clock integrals, Fourier estimate, Gaussian frame operator,
initial-time summation and correlated-prior asymptotics were reconstructed.

VERDICT: **NO_GAP_FOUND in the stated auxiliary and reference-law scopes.**

The reference theorems do not apply to arbitrary measurable rows by conditioning
on their clock. The negative examples use frozen correlated priors; they are
not invariant actual laws and do not disprove the target. These distinctions
are essential, not optional qualifications.

## 1. Exact clock leverage and the static obstruction

At remaining bridge length a and terminal lag h, the projected future
covariance is `h^2(a+R_h)`, so leverage is `1/(a+R_h)`. For
`nu(dq)=c q^(-1-alpha)dq`, alpha=sigma/2, the future Laplace exponent is
`b h theta^alpha/(1+2alpha)`, with b=c Gamma(1-alpha)/alpha. Integrating a
first gives log(1+q/R_h). Integration by parts in q and the negative moment
integral then give

    E integral nu(dq) integral_0^q da/(a+R_h)
                         =(1+2alpha)/(alpha h).

The clock normalization c cancels exactly. Thus a bare leverage integral
has a true logarithmic lag divergence; replacing it by an integrable
quantity would be an error.

The row obtained by integrating Gaussians with variances a_q(x)q remains
pointwise stable-comparable by Gaussian lower/upper comparison and the
Gaussian-mixture identity. On the lacunary matched bands,
`h_j=q_j^alpha` and `n_j h_j sqrt(q_j)=1`. The coefficient-potential's
first-order weighted-minus-unweighted density is the Gaussian damping
of cos(n_j x); changes of the observation density cancel at that order.
The squared posterior-label loss is therefore uniformly positive at
quadratic order. Its fixed-small-perturbation remainder is uniform on
the compact dimensionless parameter bands.

The q-band mass, bridge duration, leverage and h-band length multiply to
a constant. This proves PHR's divergent auxiliary rectangle. The full
stable lower bound belongs to the frozen row, but the repeated prior
Haar(X) times delta_0(V) is deliberately not its actual evolving law.

## 2. ABR: actual reference evolution gives a summable clock-size gain

Conditional on the reference clock, Haar initial X makes the current
position independent of the Gaussian velocity. Conditional expectation of
any bounded current label gives b(x,v) with
`sum_n |b_n(v)|^2<=1`. The projected Fourier coefficient is
`F_n(h n) exp(-theta |n|^2 h^2(a+R_h)/2)`.

After differentiating the amplitude and averaging the independent future
clock, the multiplier is

    |n|^2 h^2 exp[-c a |n|^2 h^2-c |n|^sigma h^(1+sigma)].

The mass estimate bounds its h integral by C a^(alpha-1). The stronger
estimate uses one-dimensional velocity Plancherel along n, with the exact
factor 1/|n|. Gaussian transverse Cauchy--Schwarz bounds the projected
density's squared norm by `C tau^(-1/2) integral |b_n|^2 g_tau`.
Maximizing the multiplier divided by |n| gives

    C a^(alpha-1/2), sigma<=1;       C, sigma>1.

After integration over a and a dyadic q-band [Q,2Q], this is
`C min(1,Q^beta S_s^(-1/2))`, where beta=1/2 for sigma<=1 and
beta=1-alpha for sigma>1. Negative stable moments replace S_s by
s^(1/alpha), and the physical-time integral has the summable bounds
Q^alpha, Q^(1/2)(1+|log Q|), or Q^(1-alpha), respectively.

The initial layer s=0 is included. Large q requires the finite terminal
horizon; it gives a bound C_T(1+log q), integrable against nu on q>=1.
No positive stable-clock moment is used. The finite-shell perturbation
interpretation is exact at quadratic order; a uniform nonlinear remainder
over infinitely many shells is explicitly not claimed.

## 3. GPR: the Gaussian rotation proof removes the Haar hypothesis

For a point-started reference law, conditional phase covariance is
`[[P,R],[R,S']] tensor I_d`. The observed subspace for X+hV rotates with
angle derivative `sqrt(PD)/W_h`, where D=S'-R^2/P and
W_h=P+2Rh+S'h^2.

On Hermite chaos N, Gaussian conditional expectation is the contraction
to that subspace times the N-th power of the observation correlation.
The exact frame kernel between two angles is
`cos(phi-psi)^N I` on symmetric degree-N tensors. The Schur integral of
its norm is at most C N^(-1/2), independently of the coefficient label.
This yields the two lag-band bounds

    C H/(a+R_H),
    C H sqrt(W_H)/(sqrt(PD)sqrt(a+R_H)).

The two past clock windows are indispensable. Their minimum M has all
negative moments, and elementary least-squares formulas give
D>=M/4 and E=P-R^2/S'>=s^2 M/16. Adding the current bridge increases
both quantities. Consequently the ratio in the second bound is at most
`C(1+H/s)M^(-1/2)`. This avoids any unsupported positive-clock moment.

The exact order exchange

    integral nu(dq) integral_0^q f(a)da
                  =(c/alpha) integral_0^infinity a^(-alpha)f(a)da

then pays all clock sizes at once. Splitting at the past covariance
scale gives gains H/s for sigma<1, (H/s)(1+log(s/H)) for sigma=1,
and (H/s)^(1/sigma) for sigma>1, when H<=s. The mass bound pays H>s.
The remaining dyadic lag sum is at most C(1+log(T/s)), whose integral
over s in (0,T) is 2CT. The starting phase point only changes means,
so the constant is uniform in that point.

This is a genuine conditional-restart result for the constant-row
reference process. The Gaussian chaos formula is not available for an
arbitrary adapted uniformly elliptic bridge martingale, and no such
replacement is hidden in the proof.

## 4. GNI: global endpoint estimates do not supply that missing formula

For smooth X in (1,2) and V=X^2, both marginals have bounded smooth
densities. Every phase slab has a uniform square-root mass bound.
For an ellipse with mass m, three separated conditional quantile blocks
give a lower bound c m^6 for det Cov(X,X^2). The identity behind this is
that the squared area of a triangle from three independent samples has
expectation 6 det Cov. Ellipse support gives Cov<=E, hence
`m<=C(det E)^(1/6)`.

These estimates survive independent velocity translations and the
uniform Gaussian comparisons used for the variable bridge variance.
Nevertheless X+hX^2 is an invertible change of X for small h. On a
matched high-frequency band, direct Gaussian Taylor expansion gives
the projected label norm asymptotic
`(1/2)exp(-n_j^2 s_theta^2)+o(1)`, uniformly in the compact band
parameters. Conditional Cauchy--Schwarz pays the small-density and tail
regions. The Gaussian variance-score L1 bound supplies a uniform cubic
remainder without assuming a positive lower density bound.

Thus every band retains positive label loss and the rectangle diverges,
despite all stated global concentration estimates. This specifically
refutes their use as a replacement for conditional velocity mixing at
fixed position. It does not refute a theorem using actual physical
evolution, which the example does not possess.

## Unchecked target-level obligation

Transfer the paid reference rectangle to the actual evolving measurable-row
law, using its signed current, source or other verified structure. The
reference Gaussian frame, a small perturbative expansion, and global
Frostman bounds do not alone discharge this obligation. The exact Holder
target remains unresolved.
