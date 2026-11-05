# Audit of the dimensionless fixed-strip ratio contact

Date: 2026-11-04. Auditor: `/root/kinetic_regularization`.
Source: `challenge_dimensionless_ratio_contact.md`, frozen Git blob
`a36e0daa13381a93ff17e453d376ec1b4933b349` (DRC).
Result: **NO_GAP_FOUND in the stated fixed-strip scope**.

The auditor contributed the original arctangent and fixed-direction
construction. This receipt records a fresh reconstruction of the written
statement and all of its estimates; it is not an independent discovery.
The temporal closure remains open exactly as DRC6 states.

## 1. Positive source and initialization

For the native convention `TW+L_k W=g`, transport invariance of IWB's
barrier gives, literally,

    T_pair(-log Z)=L_ind Z/Z
      -K_H alpha (L_(k0)Psi_0+L_(k1)Psi_1)/Z-(g_0+g_1)/Z.

The two fields use their original source rows. Since
`Z>=c_H alpha(Psi_0+Psi_1)`, IWB bounds the barrier term by
`C_H Delta^(-sigma)` once both velocities are comparable to Delta.
There is no conversion to a newly chosen process or a favorable-source
assumption.

At the common initial time, the receiving balls about `-Ae,+Ae`
have radius `delta A`. Their actual VFC/DSC mean error is
`C_delta alpha A^sigma`. The relative hinge is zero when delta is
small. The perpendicular and mean penalties cost at most
`C(K_perp+K_m)delta^2 log A`; the barrier costs `O_H(alpha A^beta)`.
Thus DRC5 follows by fixing the placement constants, then delta, then A.
The bounded spatial bases make the initial ratio term `O(C_A A^(-p))`.

## 2. Placement and confinement

The score threshold and positivity give both

    P_vel<=(sigma+2 epsilon)log A,
    Psi_0+Psi_1<=C_H A^(sigma+2 epsilon),

after absorbing `exp(O((log A)^r))` into `A^epsilon`. This uses
`r<1`; no constant uniform as `r` tends to one is asserted.

Taking `K_r>4(sigma+2 epsilon)` forces `a<=-A/2`.
Since `A^2+a^2<=5a^2`, a sufficiently large `K_perp` yields
`|w_perp|<=|a|/10`. Similarly `A^2+Delta^2<=5Delta^2`, so a
sufficiently large `K_m` gives `|vbar|<=Delta/4`.
The latter implies `Delta/4<=|v_i|<=3Delta/4`; it is the needed
source bound and not an upper bound on Delta in terms of A.

From the barrier,

    |x_i-tv_i|<=C_H A^((sigma+2 epsilon)/M) Delta^((M-beta)/M).

Dividing the difference by `(A^2+Delta^2)^(p/2)` gives precisely

    |s|<=C_H A^((sigma+2 epsilon)/M) Delta^(-sigma-beta/M)
              +H Delta^(-sigma).

Using `Delta>=A/2` proves DRC8. The exponent is positive because
`sigma M>sigma-beta+2 epsilon` for sufficiently small epsilon.
All constants retain their fixed-horizon dependence.

## 3. Local receiving estimate and all-dimensional ratios

On a mark ball `|q|<=c Delta`, with c chosen after the placement
constants, all denominators remain comparable to Delta. If the
relative hinge is active anywhere on this ball, `Delta=O(A)`;
its curvature `C log A/A^2` therefore is `O(log A/Delta^2)`.
Otherwise it is identically flat there. The perpendicular numerator
and the mean numerator, together with their rational denominators,
have two velocity derivatives bounded by `C log A/Delta^2` on
the same ball. This holds in every dimension.

For fixed Y, differentiating
`s=(Y.e)(A^2+|w|^2)^(-p/2)` gives derivatives of order one and
two bounded by `C|s|/Delta` and `C|s|/Delta^2`. DRC8 therefore
bounds the additional local arctangent curvature by
`C C_A|s|/Delta^2`.

The paired exponential contact inequality retains the favorable
cosh of the linear increment. Dropping that cosh only after pairing
leaves the adverse integral

    C Delta^(-sigma){(log A)^(sigma/2)+C_A|s|}.

Indeed, integrate `min(1,C log A |q|^2/Delta^2)` for the first
term and `C C_A|s| |q|^2/Delta^2` on the local ball for the second.
For larger marks, positivity of the actual receiving Z alone bounds
the negative part by one. Its rate is `C Delta^(-sigma)`;
no exponential of the bounded spatial penalty is incurred.

## 4. Native limits and the time conclusion

For fixed H, alpha and A, the score level set is spatially compact
by IWB coercivity. The velocity bound supplied by that compactness
allows the native index to be taken sufficiently large that its
essential source remainder is smaller than the strictly positive
transport margin. A finite receiving-ball extremal passage first
extends the classical-source inequality to contact points; positivity
bounds the omitted adverse receiving tail by its finite rate. This
does not require evaluating an essentially bounded source at an
exceptional input selected by a contact map.

Finally,

    T_pair P<=-c(log A)^r Delta^(-sigma),

whereas its adverse collision and source allowance is at most
`C_H[1+(log A)^(sigma/2)+(log A)^r C_H A^(-kappa)]Delta^(-sigma)`.
For fixed H this is strictly smaller when A is chosen large.
At an interior spacetime maximum, or at the initial face of the
native strip, the one-sided derivative has the opposite sign.
The high maximum is consequently forced to the future face.

This conclusion crosses `Y.e=0` without an ordered-boundary
assumption. It neither excludes the future face nor permits taking
H to infinity with A fixed. DRC's exact parameter order and its
remaining temporal obligation are indispensable parts of the result.
