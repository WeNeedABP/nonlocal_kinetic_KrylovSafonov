# Scalar reduction and a certified rank-grid error for QSR

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary written derivation, self-checked; separate review pending.
This refines the evaluation of QSR2, frozen in
`rankwise_sign_selective_remainder_20261026b.md` at
da3e30ce0d9651f399a613fee00776cc97ee330e. It is not a certificate for any
saved numerical profile or global kinetic sign.

## SQC1. Exact scalar reduction of the two-quantile supremum

Fix a receiving base W and write Delta(t)=g(W+t)+g(W-t)-2g(W).
Let l=a^(1/sigma), h=A^(1/sigma), D=h-l and r>0. Put

    Omega(R)=sup_(0<=d<=R)Delta(d),

which is nonnegative because Delta(0)=0. QSR's exact rankwise envelope
has the equivalent one-dimensional form

    B(W,r)=max_(2lr<=s<=2hr)
      min{Delta(s),Omega(min(s-2lr,2hr-s))}.          (SQC1.1)

Indeed, at fixed s the allowable d interval is
0<=d<=min(s-2lr,2hr-s). Its maximum length is Dr. Maximizing
min(Delta(d),Delta(s)) over that compact interval equals
min(Omega(d_max),Delta(s)); continuous g attains the maxima. This is
an exact reduction, not an exchange of an infimum and a supremum.

## SQC2. A finite running-maximum grid and its rigorous error

For an integer M>=1, sample

    d_i=Dr i/M,             i=0,...,M,
    s_j=2lr+Dr j/M,         j=0,...,2M,
    k(j)=min(j,2M-j).

Compute

    Omega_i^M=max_(0<=k<=i)Delta(d_k),
    B_M(W,r)=max_(0<=j<=2M)
                      min{Delta(s_j),Omega_(k(j))^M}. (SQC2.1)

Every sampled pair is in the true triangle, so B_M<=B. Moreover this
grid includes every pair obtained by independently rounding x_0,x_1
to the M+1 points lr+Dr i/M: its sum has index i+j, and its absolute
difference has index |i-j|<=min(i+j,2M-i-j). Extra pairs of the other
parity remain in the continuous admissible triangle and cause no issue.

Assume ||g'||_infinity<=H1 and ||g''||_infinity<=H2. Rounding each
quantile to its nearest point changes each of d and s by at most Dr/M.
Since

    |Delta'(t)|=|g'(W+t)-g'(W-t)|
                  <=min(2H1,2H2|t|),

and all intermediate marks satisfy |t|<=2hr, the minimum of the two
second differences changes by at most

    e_M(r)=(D/M) min(2H1 r,4H2 h r^2).

Taking maxima proves the signed two-sided enclosure

    B_M(W,r)<=B(W,r)<=B_M(W,r)+e_M(r).              (SQC2.2)

For 1<sigma<2 its FULL integrated rank error is finite and explicit:

    int_0^infinity e_M(r)r^(-1-sigma)dr
      =(D/M)(4H2 h)^(sigma-1)(2H1)^(2-sigma)
                 [1/(2-sigma)+1/(sigma-1)].         (SQC2.3)

Split at r=H1/(2H2 h). Zero derivative bounds are interpreted by a
limit (the relevant second differences are then zero). This bound is
uniform in W. A local or truncated-rank calculation can be sharper.
No radial quadrature, angular interpolation, capture-cell, or positive
exponent error is included in SQC2.3.

## SQC3. The omitted tiny-rank integral has a signed leading term

If g'' is globally Lipschitz with constant H3, Taylor's theorem gives

    |Delta(t)-g''(W)t^2|<=H3|t|^3/3.

Maxima and minima are 1-Lipschitz in the uniform norm. Hence for a
cutoff R>0,

    int_0^R B(W,r)r^(-1-sigma)dr
      =c(W) g''(W)R^(2-sigma)/(2-sigma)+error,

    |error|<=H3(2h)^3 R^(3-sigma)/[3(3-sigma)],     (SQC3.1)

where c(W)=D^2 when g''(W)>=0 and c(W)=4l^2 otherwise. For positive
curvature the minimizing sign uses d and the worst quantiles maximize
d=Dr; for negative curvature it uses s and the worst quantiles minimize
s=2lr. This proves the leading coefficient without a sampling argument.

For the old independent positive-part residual the analogous leading
term is [g''(W)]_+ R^(2-sigma)/(2-sigma), with error at most
H3 R^(3-sigma)/[3(3-sigma)]. A finite log-radius grid must not silently
discard either of these contributions, especially as sigma approaches2.

## SQC4. Explicit derivative bounds for the new spline profiles

The diagnostic profile is

    g(x)=g_0(x)+S(asinh x),
    g_0(x)=(m/2)log P(x),   m=1+sigma,
    P(x)=x^2+[1-x^2/9]_+^4,
    S(u)=sum_j c_j B_3((u-u_j)/b),  u_j spaced by b.

B_3 is the centered cardinal cubic B-spline, with value
2/3-t^2+|t|^3/2 for |t|<1, (2-|t|)^3/6 for 1<=|t|<2, and zero outside.
Extend the finite coefficient sequence by zero in both directions and
write D_k=max_j |Delta^k c_j| for k=1,2,3.

The elementary derivative identity expressing B_3' as a difference of
two shifted nonnegative quadratic B-splines, followed twice more by
the corresponding lower-degree identities, gives

    ||S'||<=D_1/b,  ||S''||<=D_2/b^2,
    Lip(S'')<=D_3/b^3.                             (SQC4.1)

The lower-degree translates form a partition of unity; equivalently
these inequalities follow by differentiating the displayed piecewise
polynomials and telescoping the coefficient differences. At cubic
knots the third derivative need only exist almost everywhere; S'' is
globally Lipschitz.

For the base, P>= (1+x^2)/2, |P'|<=2|x|, 0<P''<=3, and |P'''|<=13
on |x|<=3; outside, P=x^2. The bounds at the joins hold through the
needed derivatives because the fourth-power cutoff is C3. For example,
inside the support, with u=1-x^2/9,

    P''=2-(8/9)u^3+(16/27)x^2u^2,
    P'''=(16/9)x u^2-(64/243)x^3u.

These formulas imply

    ||g_0'||<=m,  ||g_0''||<=3m, Lip(g_0'')<=40m.

Indeed |P'/P|<=2, P''/P<=6 and |P'''/P|<=26; applying the three
logarithm derivative formulas gives the stated bounds. The elementary
asinh derivative bounds |u'|,|u''|,|u'''|<=1 then yield valid choices

    H1=m+D_1/b,
    H2=3m+D_2/b^2+D_1/b,
    H3=40m+D_3/b^3+3D_2/b^2+D_1/b.                 (SQC4.2)

These quantities can be enclosed directly from the finite serialized
coefficients. Their availability does not certify a numerical generator
until all other integration, angle, flow, and positive-exponent errors
are also bounded.
