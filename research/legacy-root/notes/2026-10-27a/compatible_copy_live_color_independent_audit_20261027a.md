# Independent reconstruction of the live-color compatible-copy balance

Date: 2026-10-27. Reviewer: `/root/physical_winners`.

CANDIDATE_VERSION: `compatible_copy_live_color_balance_20261027a.md`,
Git blob `135ba765a343c61e2aea461d61b8aaa4aba74943`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate agent, with shared research
context. Before the candidate was written, the reviewer independently
derived and sent its jump cross-term formula and its square-root energy
bound to the author. This is therefore a reconstruction with disclosed
prior interaction, not a blind or fresh-context audit. The reviewer read
the full written candidate and SCP's full construction.

SCOPE_CHECKED_AND_NOT_CHECKED: the exact quadratic posterior identity for
an existing conservative law and a live classical/Itô color, its actual
source and jump-energy correction, and the positive-horizon rectangle and
continuous-color lower edge. No stopped-law entropy rectangle, useful
positive overlap bound, or unrestricted Hölder conclusion was checked or
claimed. SCP's independent density/score audit remains a dependency.

VERDICT: NO_GAP_FOUND within the stated conservative-law scope.

## 1. Reconstructing the sign and the missing product term

Let the forward generator be `A=v.grad_x+L_K`, and assume
`(partial_t+A)F=g`. For a fixed smooth test psi, Itô's product formula
is

    d E[F(t,Z_t) psi(Z_t)]/dt
      =E[F A psi + g psi + int K delta F delta psi].

The last term persists even when g=0. Thus convolving the weighted law
`F rho` does not give the evolution of a conserved attached label.
Substitute `psi(z)=k_h(o-z)`. The cross-density is exactly

    J(o)=int rho(dz) int K(z,w) delta_w F
                         [k_h(o-z-w)-k_h(o-z)]dw,

where w denotes the vertical phase increment. Testing by the perspective
derivative `2m(o)` and changing the output integration variable gives

    int m(o)J(o)do
      =int rho(dz) int K(z,w) delta_wF
                            [P_hm(z+w)-P_hm(z)]dw.

This verifies both the sign and the absence of an additional factor 1/2.
The passive part is the pre-jump-color current, as stated in LCB1.2.
For the positive symmetric copy generator,

    int [2m L_R(pm)-m^2 L_R p]
      =int p[2m L_Rm-L_R(m^2)]
      =-int p Gamma_Rm.

Finally `M'=int g d rho`; subtracting the derivative of M squared
centers the source and leaves exactly `2 S`. The resulting equation is
`(partial_t+partial_h)E=T-D_R+2C+2S`.

## 2. The readout estimate is uniform in the hidden law

SCP gives `|grad_v k_h|<=C h^(-1/sigma) k_h`. The quotient derivative
has the direct conditional form

    grad_v m(o)=E[(F-m(o)) grad_v log k_h(o-Z)|O=o].

Since the color and its posterior lie in [0,1], this proves the claimed
uniform pointwise gradient estimate without assuming a density, compact
support, a color modulus, or a moment of the hidden law. Together with
boundedness of m it gives

    |delta_wm|^2<=C min(1,|w|^2 h^(-2/sigma)).

Jensen under the same copied noise pays the square of `delta_w P_hm`.
Integration against the true upper kernel is finite and equals at most
`C h^(-1)`: the two radial integrals are proportional to
`r_h^(-2) r_h^(2-sigma)` and `r_h^(-sigma)`, with
`r_h=h^(1/sigma)`. Cauchy--Schwarz in the original hidden jump measure
therefore gives `|C(t,h)|<=C sqrt(a(t)/h)`.

There is no logarithmic divergence in this mixed term: integrating
`h^(-1/2)` on (0,H) gives `2 sqrt(H)`, and then Cauchy--Schwarz in
physical time gives `C sqrt(H T A)`. The source contribution is bounded
by `2 H G`. Every original small jump and large jump has been retained.

## 3. Positive-horizon weak-law justification

At positive h, the copy and its first two derivatives have the relative
bounds established in SCP. Thus the posterior has bounded first and
second phase derivatives on each fixed positive-horizon interval. The
frozen current can be centered using increment evenness; its second
velocity difference is integrable at zero, and its bounded tail is
integrable at infinity. No principal value is replaced by an unsigned
first-difference integral.

The cross-current is absolutely integrable on the rectangles at issue
by the actual jump-energy assumption and the readout estimate above.
One can apply truncated test-generator identities on the original law;
there is no need to replace that law by a family of truncated processes.
The symmetric reference dissipation is nonnegative, and its truncated
forms increase to the full form. For fixed positive h, its finiteness
also follows from bounded posterior phase derivatives and the Lévy
integrability of R_h.

The output transport is handled only after combining the actual and
noise transports. A cutoff at velocity radius N and position radius
N squared has `|v.grad_x cutoff|<=C/N`. The perspective integrand is
bounded by p, of total mass one, so the error vanishes without requiring
`int |v|p<infinity`. This is especially relevant for sigma<=1. Other
jump cutoff errors have bounded integrands and stable integrable tails;
local test regularization and the relative copy derivative bounds
justify the perspective chain rule. The ordinary density equation
itself can be read distributionally before this passage.

## 4. Fine edge and rectangle orientation

For every fixed t, use the bounded continuous F(t,.) as a comparison
estimator for F(t,Z) from `Z+G_h`. Because `G_h` tends to zero in
probability, bounded convergence after conditioning on Z gives
`E|F(t,Z+G_h)-F(t,Z)|^2 ->0`. Conditional-mean optimality then gives
`E(t,0+)=Var_rho F`. The posterior variance is bounded by 1/4, so its
physical-time integral passes by dominated convergence.

Integrating `(partial_t+partial_h)E` gives the exact signs of LCB4.1.
After the lower edge is removed, solving for the actual variance
integral adds the nonnegative `int D_R` to the right side. Therefore
one may not discard this dissipation to deduce an upper variance bound.
Nor does a small source/energy budget multiply the separate passive
term T: the formula identifies it as an additive term. LCB correctly
retains both limitations and asserts no target-closing estimate.

The only endpoint qualifications are those stated in the candidate:
retain the common horizon cutoff unless the two separate passive and
reference integrals are known finite, and pay any stopping or exit
measure separately. This audit found no missing argument within that
qualified conservative-law statement.
