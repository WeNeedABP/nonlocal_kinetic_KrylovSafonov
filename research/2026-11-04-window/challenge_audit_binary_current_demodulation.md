# Independent audit: the common-row binary current calibration

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Audited source: `regularization_binary_current_demodulation.md`, frozen
Git blob `b41ae91626d744be5e16656d0ba2010af7a6f8c2` (BDM).
Outcome: **NO_GAP_FOUND in the stated auxiliary scope.** This receipt
does not assert a counterexample to the saved native Hölder problem.

## 1. Exact entropy identity

For a finite symmetric physical mark annulus, differentiating
`sum_i integral p_i log(p_i/p)` gives the physical contribution
`sum_i integral r_i(z,w)[log pi_i(z+w)-log pi_i(z)]`. The source term
from differentiating the denominator is exactly included because the
colored derivatives sum to the uncolored derivative. Writing
`r_i=pi_i r+C_i` gives BDM2, including its nonzero covariance term.
Writing `r_i=r theta_i` instead gives BDM3 with the indicated order of
the two relative entropies. The source correctly forbids splitting
these two terms at infinite activity without an integrability bound.

## 2. Initial observed posterior and the two derivatives

The correlated Gaussian with covariance
`h [[a,c],[c,1]]` has conditional spatial mean `cv` and conditional
spatial variance `(a-c^2)h`. Consequently the exact posterior in BDM7
and all its attenuation factors are correct. If `q=a-c^2`, averaging
the quadratic entropy expansion over normalized Haar measure gives

    I_h(0)=epsilon_n^2 exp(-qh)+O(epsilon_n^4)
              + terms exponentially small in n^2.

The differentiated remainder has the same order at fixed positive h,
which proves BDM8.

For the physical derivative, write the centered observed colored
density as `Q_h=p_(1,h)-p_h/2` and put `a_h=Q_h/p_h`. The exact
entropy derivative is

    integral Phi'(1/2+a_h) Q_(h,t)
        + [Phi(1/2+a_h)-a_h Phi'(1/2+a_h)] p_(h,t).

This form directly verifies that no constant half-prior term was lost.
The low mode of `Q_(h,t)` has coefficient
`(-a_0 epsilon_n+delta eta/2)s_1`. Meanwhile
`Phi'(1/2+a_h)=-4 epsilon_n s_1 cos(x-cv)+O(epsilon_n^3)`.
Moving the stable generator onto the bounded exponential gives

    integral cos(x-cv) L_0^v[g_h(v) cos(x-cv)]
                                                =-|c|^sigma/2.

These three facts give exactly the two coefficients in BDM12.
The zero spatial mode in the second entropy term integrates to zero
because its Haar average is independent of v and `integral L_0 g_h=0`.
Other modes remain exponentially attenuated; an L1 bound for the
stable generator of a modulated Gaussian grows only polynomially in
the modulation frequency. The nonlinear entropy remainder contributes
`O(epsilon_n^3)=o(epsilon_n^2)`. Thus the stated positive derivative
and the linearly diverging ratio are justified.

The original transport contribution really is zero at physical time
zero because the actual initial velocity equals zero. This observation
does not set a nonzero transport/observation commutator to zero at later
times. The source only uses the genuine initial physical derivative.

## 3. Pure spatial labeling

In a cell centered at `2pi j/n`, writing the local coordinate as `y/n`
gives `cos((n-1)x)=cos(y-x_j+O(1/n))`. Integration on the centered
subinterval `|y|<=pi p_j` produces
`sin(pi p_j) cos(x_j)/pi` after the normalized cell average; the odd
sine term vanishes. Summing the cell quadratures proves BDM14 with the
stated `C1/n` error. The exact half-prior follows from
`sum_j cos(2pi j/n)=0`.

At `epsilon_n=n^(-1/3)`, the quadrature error is `O(epsilon_n^3)`.
The coefficient `sin(pi p(x))/pi` is `1/pi+O(epsilon_n^2)` in every
fixed smooth norm. Applying fixed Gaussian kernels preserves these
orders, and applying the velocity stable generator preserves the
corresponding integrated error estimates. The same calculation as
above therefore gives the coefficient `2 delta/pi` in BDM15.

## 4. What has and has not been calibrated

The row is a single smooth deterministic function of the original
spatial source, uniformly between the prescribed bounds, and both
colors use that same row. Its stable SDE is a genuine kinetic process
with exact `X'=V`. No posterior coefficient has been substituted for
the original row. The unbounded current/dissipation ratio therefore
rules out the proposed general binary-information absorption even for
this concrete common-row class.

Only initial spatial readability is present in the pure-label version.
The construction does not supply the native small-source classical
field, opposite sharp anchors, or readability on a fixed positive
horizon. BDM6 retains exactly these limitations. A native compensating
identity could use those extra hypotheses without contradicting BDM.
