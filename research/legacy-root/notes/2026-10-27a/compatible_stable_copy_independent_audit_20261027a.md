# Independent reconstruction of the compatible stable-copy passive bound

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `compatible_stable_copy_sublinear_passive_budget_20261027a.md`
(SCP), frozen `131b045e7960c4b7100443e9d5e3cf2ba87f9755`.

Result: **NO_GAP_FOUND in SCP1--SCP7 within the stated frozen-prior and
physical-identity scope.** The reviewer reconstructed every ingredient,
including the paired-current estimate directly rather than assuming it
from UCP. The author and reviewer discussed a subsequent readout-energy
and live-color extension only after this reconstruction; that extension
is separate from the reviewed file. No actual-law entropy rectangle or
target regularity theorem is claimed here.

## SCA1. The copy and the two positivity identities

For `r=x/(hv)`, differentiating the exact Levy density gives
`partial_h n_h=-r a'(r)|v|^(-2-sigma)/h` and
`(partial_h+v partial_x)n_h=(1-r)a'(r)|v|^(-2-sigma)/h`.
Both are nonnegative with the stipulated flat interval and monotonicity.
The large-|r| formula makes the density independent of v near v=0 at
each nonzero x, so the smooth extension across that line is valid.

The Levy measure scales exactly under
`(x,v)=(h^(1+1/sigma)X,h^(1/sigma)V)`, including the determinant factor.
Thus the probability scaling in SCP1.3 is correct. The difference of
two ordered Levy measures is a valid positive band measure, giving the
independent convolution channel and monotone posterior energy.

If psi_h is the Levy exponent, Fourier transport is
`-xi.partial_eta`, and the exponent of
`R_h=(partial_h+v partial_x)n_h` is
`partial_h psi_h-xi.partial_eta psi_h`. Hence

    partial_h k_h+v.partial_x k_h=L_(R_h) k_h

has the stated sign. Products of independent coordinate-plane copies
preserve these identities and the kinetic scaling. The reference
generator has positive Levy measure, but is not an original physical
velocity generator; the proof correctly keeps that distinction.

## SCA2. Total likelihood bounds and band scores

For one total-copy plane, the small-jump characteristic function and
all its derivatives decay rapidly. Its inverse Fourier density and
all derivatives are Schwartz. The bounded-jump exponent is smooth
even when sigma is at least one: its first derivative uses the sine
cancellation, and its second and higher derivatives use bounded-jump
moments. Removing the finite large-jump part preserves high-frequency
stable lower growth.

The compound-Poisson convolution series with
`b(z)=(1+|z|)^(-2-sigma)` has density bounded by Cb because
`b*b<=Cb`. Differentiating only the Schwartz component gives
`|D^j k_1|<=C_j b`, for j up to two. One large jump gives the far-field
lower bound. Two opposite large jumps give a uniform compact lower
bound after averaging a fixed positive-mass portion of the small-jump
law. Therefore `c b<=k_1<=C b` and the relative first/second derivative
bounds are justified globally.

These estimates imply the polynomial vertical likelihood ratio and
bounded vertical score, with exponent `M=d(2+sigma)`. They persist under
arbitrary probability convolution without any prior-density bound.

The band copy need not have a uniform angular lower density. Its two
separated positive angular cones suffice: the Gaussian-mixture Gram
matrix is bounded below by a constant times the minimum of the two
positive stable cone masses. All their negative moments exist from
the Laplace-transform integral. Conditional expectation of Gaussian
scores then yields the fourth score moment of the actual band density.
No global band likelihood comparison is used or needed.

## SCA3. Exact posterior debit and paired current

The channel `Y -> O=Y+B_h` has preceding label
`A=m_(h/2)(Y)`. Conditional expectation and the variance decomposition
give exactly

    E|A-m_h(O)|^2=e(h)=E(h/2)-E(h).

Differentiating the band convolution gives the conditional score
identity. Jensen followed by Cauchy--Schwarz and `|A-m_h|<=1` yields

    integral p_h |grad_v m_h|^2
       <= e(h)^(1/2) [E|score(B_h)|^4]^(1/2)
       <= C h^(-2/sigma)e(h)^(1/2).

The score moment is averaged under the original band noise after
integrating the output, so an arbitrary hidden prior does not alter it.

For clarity, the paired-current estimate can be reconstructed without
any posterior-density comparison. Fix a symmetric mark density a_z(w)
for each hidden state. Put `k=k_h(o-z)`, `k'=k_h(o+(0,w)-z)`,
`Delta=m(o+(0,w))-m(o)`, and `m_mid=(m(o)+m(o+(0,w)))/2`.
Pairing `(o,w)` with `(o+(0,w),-w)` gives the exact integrand

    (k-k') (F-m_mid) Delta.

The likelihood difference is bounded by
`C min(1,|w|/r_h)(k+k')`. Replace mismatched residuals by the matched
residuals `F-m(o)`, `F-m(o+(0,w))` plus at most `|Delta|`.
Cauchy--Schwarz, followed by the state-independent Gaussian mark
envelope, gives

    C[D_A+sqrt(E_pre I_A D_A)].

The matched residual squares average to E_pre. The increment squares
average to D_A after the base-point change. Applying this calculation
channel by channel and then Cauchy--Schwarz over q and direction keeps
the absolute value before current-channel integration. Symmetric
small/large mark restrictions preserve the pairing. This proves the
estimate used in SCP4 without assuming that the state-dependent mark
is independent of its hidden state.

## SCA4. Exponents, all mark sizes, and all horizons

For `|w|<=R r_h`, the segment formula and polynomial shift likelihood
bound give

    D_small <= C h^(-1) R^(M+2-sigma) e(h)^(1/2).

Inserting it into the paired-current inequality gives the safe weaker
bound `C h^(-1)R^K e(h)^(1/4)`, with `K=M+2-sigma`.
For larger marks, retain both endpoint residual squares in the exact
current identity. The shifted residual is at most
`min(1,C(1+|w|/r_h)^M E_pre)`. Raising to
`gamma=sigma/(2M)` and integrating the entire stable tail gives
`C h^(-1)E_pre^gamma R^(-sigma/2)`. All overshoots are retained.

Since `e<=E_pre<=1` and `gamma<1/4`, the stated optimizing R is at
least one. It gives precisely

    vartheta=sigma/[8(M+2-sigma/2)],
    A=gamma K/(K+sigma/2),
    current <= C h^(-1)e^vartheta E_pre^A.

The zero-debit cases follow by letting R increase, not by dividing by
zero. The monotone energy telescope has exact total `(log 2)V`.
The Holder comparison bounds E_pre by
`min(V,C H^2 h^(2eta/sigma))` with constants uniform for the stated
eta range. Holder's inequality on logarithmic horizon measure gives
the exponent `1-vartheta` in the full fine-horizon budget.

For coarse horizons, relative first/second derivatives of the total
copy compare every translated hidden likelihood to one fixed origin.
They give the stated uniform posterior-amplitude and gradient bounds.
The stable difference integral is then integrable at infinity. On the
finite remaining horizon interval, the final candidate retains the
`V^(A+vartheta)` term, which is absorbed by the displayed main bound.
Thus no uniform coarse endpoint or variance power is missing.

## SCA5. Physical compatibility and accepted limitation

In the actual convolution, observed transport minus hidden transport
contributes `(w_v.partial_(w_x)k_h)*rho`. Adding the auxiliary horizon
derivative turns precisely this combined kernel into `L_(R_h)k_h`.
The physical collision remains the original hidden-state-dependent
current. For a conserved attached label the perspective identity is
therefore the stated passive current minus the nonnegative reference
Dirichlet energy. The signs in SCP7.1--SCP7.2 check.

The accepted theorem is a full absolute passive-current budget for a
new, unrevealed, compatible stable observation and arbitrary compact
phase priors with the stated single-valued Holder color. The Gaussian
current mark is independent of that unrevealed copy. Earlier revealed
Gaussian-clock counterexamples do not concern this observation law.

The source/energy correction for a live solution color, stopping and
exit terms, and the entropy-rectangle endpoint implication remain
separate obligations. The candidate explicitly preserves them. In
particular the sign of the reference energy cannot be discarded in
whichever direction would be convenient for a desired endpoint bound.
No unrestricted target resolution follows from this audit alone.
