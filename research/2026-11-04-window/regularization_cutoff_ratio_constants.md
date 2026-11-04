# What the three-jump proof costs as the inner cutoff ratio vanishes

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: CRC. Status: explicit proof-constant calculation and
quantifier audit. This is NOT a lower bound on the true occupation
norm and NOT an impossibility theorem for the full stable target.

Input: TJK `bfce06ef4905bb8bc576904d68816798a19d95c0`, audited in
`c45fd495cb6c1738452cfe7cb2ebb920344a061d`; BMK
`d9479933fac674a83de5cc395096947959744770`.

## CRC1. Truncated normalized stable rows

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. Let 0<epsilon<=1 and
0<beta<=1/2. Consider an actual pure-jump martingale with X'=V and
predictable even compensator

    n_t(dw)=epsilon^(sigma-2) k_t(w)|w|^(-d-sigma)
                       1_{beta epsilon<=|w|<=epsilon}dw,
    lambda<=k_t(w)=k_t(-w)<=Lambda.                   (CRC1)

Its covariance is bounded above and below by structural positive
constants uniformly in epsilon and beta, since its radial second
moment is proportional to `1-beta^(2-sigma)`. Its fourth moment is
at most C epsilon^2. Therefore BMK's p>1 and observation threshold
`h_0=C_0 epsilon^2` can be fixed independently of beta.

The clock and pointwise density bounds, however, are

    c epsilon^(-2) beta^(-sigma)
                  <=n_t(R^d)<=C epsilon^(-2) beta^(-sigma),
    n_t(dw)/dw<=C epsilon^(-d-2) beta^(-d-sigma).       (CRC2)

Set the natural short waiting-time scale

    h_beta=epsilon^2 beta^sigma.                      (CRC3)

The constants c,C below depend only on d,sigma,lambda,Lambda.

## CRC2. Recompute the exact TJK lag weight

Split the middle gap into the large interval `[h_beta,infinity)` and
dyadic bands `[a h_beta/2,a h_beta)`, with a=2^(-k), k>=0. Conditional
two-mark domination supplies the factor

    C epsilon^(-2d-4) beta^(-2d-2sigma)
                               exp(-c ell/h_beta).

The actual source-birth rate costs another
`C epsilon^(-2) beta^(-sigma)`. The phase mark map still has determinant
r^d. The Gaussian rectangle supplied by BMK has volume
`epsilon^(2d)(ell+h_0)^d`. Thus the lag weight in the analogue of
TJK14 is

    w_(beta,I)(ell)
       =C epsilon^(-6) beta^(-2d-3sigma)(ell+h_0)^d
          exp(-c ell/h_beta)
          int_(I intersect(0,ell))(ell-r)r^(-d)dr.     (CRC4)

Now put ell=h_beta z and r=h_beta b. The epsilon powers cancel, while
the beta exponent is exactly

    (-2d-3sigma)+sigma(2-d)+sigma=-d(2+sigma).

Consequently

    int_0^infinity w_(beta,I)(ell)d ell
       =C beta^(-d(2+sigma))
          int_0^infinity(C_0+beta^sigma z)^d exp(-cz)
             int_(J intersect(0,z))(z-b)b^(-d)db dz,  (CRC5)

where J=I/h_beta. As in TJK15--16, the remaining integral is bounded
by a constant for J=[1,infinity), and by `C a^(1-d)` for
J=[a/2,a). Therefore the TJK argument gives

    ||r_*||_Lp<=C beta^(-d(2+sigma)),
    ||r_k||_Lp<=C beta^(-d(2+sigma)) 2^(k(d-1)).       (CRC6)

The small-gap ACTUAL mass still satisfies `||r_k||_1<=C2^(-k)` with
constants independent of beta: the next-gap probability is at most
C a, the next flight mean is at most C h_beta, and the expected source
count is at most C/h_beta. These factors cancel as before.

For any fixed 0<theta<1/d, define `1/q=1-theta+theta/p`. Interpolation
and the geometric sum give

    ||r_epsilon,beta||_Lq
       <=C_theta beta^(-d(2+sigma)theta),
    remainder mass<=C epsilon^2 beta^sigma.            (CRC7)

In particular TJK's choice theta=1/(2d) yields the explicit bound

    ||r_epsilon,beta||_Lq<=C beta^(-(2+sigma)/2).       (CRC8)

These are upper bounds furnished by this proof. They do not assert
that the norms themselves diverge at that rate, or at all.

The scale behind the calculation is transparent. Typical very early
marks have size beta epsilon and typical waiting times have size
epsilon^2 beta^sigma. Their two-mark phase volume is of order

    (beta epsilon)^d
       (epsilon^3 beta^(1+sigma))^d
          =epsilon^(4d) beta^(d(2+sigma)),

whereas the fixed-cutoff BMK phase volume is epsilon^(4d). CRC6 is the
cost of dominating those very short-clock phase rectangles by that
larger observed scale. This interpretation is only a calibration of
the upper-bound argument.

## CRC3. Frozen-history deletion is legitimate but not uniform fidelity

Suppose instead that the actual old row is CRC1 without the lower
cutoff. On the SAME retained filtration, delete its compensated marks
with |w|<beta epsilon and define

    V^beta=V-M_(<beta epsilon),
    X^beta=X-int_0^t M_(<beta epsilon,s)ds.

The remaining process is a martingale with literal `X^beta'=V^beta`.
Its row is still the old predictable row, now restricted to the
annulus. It need not be a Markov row evaluated at the new phase, and
no such assertion is needed for CRC1. The compensated-jump isometry
and Doob's inequality give

    E sup_(t<=1)|V_t-V_t^beta|^2
       +E sup_(t<=1)|X_t-X_t^beta|^2
                                   <=C beta^(2-sigma). (CRC9)

For EACH fixed bounded continuous classical test profile, one can
choose beta sufficiently small to preserve its expected evaluation
along these paths, first on a compact phase set and then using moment
tails. This is a valid profile-by-profile statement.

It does not supply a fixed ratio for a sequence of profiles with no
uniform spatial modulus. The chosen beta_n may depend arbitrarily
strongly on the n-th profile. Applying CRC7 at those beta_n leaves
constants depending on n and therefore does not yield a uniform
occupation modulus or the strong-compactness conclusion of TSCM.

## CRC4. The diagonal quantifier failure, stated without an impossibility claim

The estimate supplied by CRC7 has the form

    mu_n(E)<=C epsilon_n^2 beta_n^sigma
                       +C beta_n^(-kappa)|E|^delta,
    kappa=d(2+sigma)theta>0,   delta=1-1/q>0.           (CRC10)

If beta_n->0 is profile-dependent, `|E_n|->0` alone does not force
the second term to vanish. For example, the numerical choice
`|E_n|=beta_n^(kappa/delta)` keeps that term of order one. This is a
logical calibration of the estimate, not a construction of actual
concentrating process laws.

Letting theta_n decrease with beta_n can keep the displayed constant
bounded, but then q_n decreases to one. This does not repair uniform
integrability: if beta_n=exp(-n^2), theta_n is of order n^(-2), and
|E_n|=exp(-n), then `|E_n|^(1-1/q_n)` tends to one rather than zero.

Even a supplied modulus `|F_n(z)-F_n(z')|<=C|z-z'|^(alpha_n)`, with
alpha_n->0 and structural C, would only give directly from CRC9 an
error bounded by

    C beta_n^((2-sigma)alpha_n/2)

on the corresponding bounded phase range. Making THIS direct bound
tend to zero requires `alpha_n |log beta_n|->infinity`. The constants
in CRC8 then grow rapidly; the bound provides no uniform power
estimate. This observation does not rule out a stronger native
fidelity mechanism using the equation or its curvature budgets.

The missing step remains a profile-independent fixed-ratio transfer,
or a new occupation estimate whose constants stay controlled as beta
vanishes. A pathwise diagonal approximation by itself proves neither.

