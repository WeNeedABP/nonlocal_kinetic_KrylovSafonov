# A height-entropy ledger for localized feature births and phase errors

Date: 23 November 2026. Author: `/root`.
Identifier: **HEB37**.
Status: **proved auxiliary actual-law estimates; independent audit requested**.
These estimates do not pay the remaining localized-feature/kernel product
or the signed covariance-copy adaptation in the candidate under investigation.

## 1. Actual caps, buffer, and the features being estimated

Use the literal DCC/PGC cap fields on one actual common source-feasible law,
with full even row q in [a,b] and max(f_0,f_1)=H. The exact PGC source is
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`; ACP37 is
`b05326efae305434232da62cc60ed8a8ceca355e`. Assume their unscaled budget M
controls uniformly

    sup_t E D_t,  E int sum_i |A_q f_i|dt,
    E int Gamma_q(c)dt <= C M/H,
    D=min(f_0,f_1), c=(H+f_0-f_1)/(2H).                (H1)

The third expression in H1 is the normalized cap-contrast estimate, with
its own factor H^-1. All constants below are structural. Fix a common
future buffer u with 0<=u<=u_0 and

    h_i=f_i+u, A_q h_i+delta J_i<=-eta.

Choose u_0<=L<=H/2, and define

    a_i=(1-h_i/L)_+, g_i=a_i^2, G=g_0+g_1<=1,
    U=(1-c)(1-g_0)+c g_1.                              (H2)

The inactive cap H has g_i=0; both g_i cannot be positive at the same phase.
The square of the positive part is C1,1 in its scalar argument. Its exact
jump chain rule is valid by the full quadratic small-mark bound and bounded
tail. One can equivalently use convex scalar regularizations and pass their
dominated receiving remainders to the limit. No fictitious pointwise second
derivative at the scalar cutoff is needed.

Convexity and the exact one-dimensional remainder give

    A_q g_i>=Gamma_q(a_i)>=0.                          (H3)

Indeed, for t=1-h_i/L and a=t_+, the convex remainder of t_+^2 at t,t'
is at least (t'_+-t_+)^2, including either crossing of zero. The linear
source term is nonnegative because the derivative in h_i is nonpositive
and A_q h_i<=0.

## 2. A one-sided scalar inequality

Put psi_L(x)=x log(1+x/L), x>=0, and let

    B_psi(x,y)=psi_L(y)-psi_L(x)-psi_L'(x)(y-x)>=0.

For every x,y>=0 and every 0<=u<=L,

    -(y-x)[g_u(y)-g_u(x)] <=12 B_psi(x,y),
    g_u(x)=(1-(x+u)/L)_+^2.                            (H4)

This is a ONE-SIDED Bregman remainder with the actual source x. It does
not use the reverse receiver's row or measure. To verify it, scale x,y by
L, write phi(x)=x log(1+x), and b=1-u/L in [0,1]. Then
g_u(x)=(b-x)_+^2, and

    phi''(x)=(x+2)/(1+x)^2.

If both x,y<=2, the g difference is at most 2|y-x| and phi''>=4/9;
the ratio in H4 is at most 9. If both x,y>=b, its left side is zero.
The remaining cases have one argument at most b<=1 and the other above 2.

If the source x>=2 and y<=b, write Delta=x-y. On [(x+y)/2,x],

    B_phi(x,y)>=Delta^2/[4(1+x)]>=Delta/12,

where this notation means the remainder with source x and receiver y,
namely int_y^x (t-y)phi''(t)dt. The numerator is at most Delta.
If the source x<=b and receiver y>=2, integrate the Taylor remainder
over t in [x,x+min(Delta/2,1)]. On this interval phi''>=4/9 and
y-t>=Delta/2. The remainder is at least
`(1/9)Delta min(Delta,1)`, whereas the numerator is at most
`Delta min(Delta^2,1)`. These cases prove the uniform constant 12.

## 3. Complementarity pays the entire height-entropy remainder

The exact scalar chain rule gives

    A_q psi_L(f_i)=psi_L'(f_i)A_q f_i+B_(psi,i),
    B_(psi,i)=int q(z,w) B_psi(f_i(z),f_i(z+w))nu(dw).

Although each individual cap may have an H-sized wrong-color mean, the
sum has the exact identity

    psi_L(f_0)+psi_L(f_1)=psi_L(H)+psi_L(D).            (H5)

The constant psi_L(H) cancels in the endpoint difference. Also
psi_L(D)<=D log(1+H/L) and
`0<=psi_L'(f_i)<=1+log(1+H/L)`. Stopped or ordinary Dynkin and H1 imply

    E int sum_i B_(psi,i)dt
           <=C M[1+log(1+H/L)].                       (H6)

All remainders are nonnegative, so H6 pays each of them without any
signed cancellation between fields or a receiver-symmetry assumption.

Because g_i is decreasing in f_i, H4 gives

    -Gamma_q(f_i,g_i)>=0,
    -Gamma_q(f_i,g_i)<=12 B_(psi,i).                   (H7)

The common u has no physical jump increment. Its actual time derivative
is retained in A_q g_i, rather than discarded when using the product rule.

## 4. Height-weighted feature births are small after division by H

The exact product formula is

    A_q(f_i g_i)=f_i A_q g_i+g_i A_q f_i
                                      +Gamma_q(f_i,g_i).

Since the inactive g is zero, `sum_i f_i g_i<=D`. The initial product
is nonnegative and can be dropped with its true sign. Equations H1,
H6 and H7 therefore yield

    E int sum_i f_i A_q g_i dt
             <=C M[1+log(1+H/L)].                    (H8)

The left side is nonnegative by H3. Globally, not just on active sources,

    c<=f_0/H, 1-c<=f_1/H.

Hence, with omega(c)=c(1-c),

    E int omega(c)[A_q g_0+A_q g_1]dt
         <=(C M/H)[1+log(1+H/L)].                     (H9)

This includes births of g_i from a source where g_i=0. Such inactive-source
births cannot be estimated by assuming that the source itself has height<L.

## 5. Full cap-contrast/feature products have the same logarithmic bound

For every mark with Delta g_i!=0, at least one endpoint has h_i<L,
and at that endpoint the other cap equals H. If the other endpoint also
has that other cap equal to H, its increment is zero. Otherwise f_i=H
at the other endpoint and

    |Delta f_i|>=H-L>=H/2, |Delta f_j|<=H<=2|Delta f_i|.

It follows in every case that

    |Delta c Delta g_i|<=(3/(2H))|Delta f_i Delta g_i|.

Using H4 and H6 gives the genuine full receiving estimate

    E int int q |Delta c|(|Delta g_0|+|Delta g_1|)nu(dw)dt
          <=(C M/H)[1+log(1+H/L)].                    (H10)

In particular H10 controls the absolute Gamma_q(c,G). The elementary
Lipschitz bound from H2,

    |Delta U|<=|Delta c|+|Delta g_0|+|Delta g_1|,

and ACP's contrast energy also give

    E int int q |Delta c Delta U|nu(dw)dt
          <=(C M/H)[1+log(1+H/L)].                    (H11)

These statements include the true large receivers. Multiplying the
receiving integrand by a translated convolution kernel and integrating
the output preserves the bound if its mass is at most one. A bounded
output multiplier only introduces its supremum norm.

## 6. Exact role in the new covariance candidate

Let r be the observed mean of c. In the material term for Cov(c,U),
the g-source coefficients have the exact decomposition

    (c-r)[-(1-c)A g_0+c A g_1]
      =r(1-c)A g_0+(1-r)c A g_1
                                  -omega(c)(A g_0+A g_1). (H12)

The first two terms are favorable, and H9 pays the last term by
O(log(H/L)/H). The other material contributions contain A c or
Gamma(c,G); H1 and H10 pay them. The receiving product involving
Delta c Delta U is paid by H11. This supplies source estimates uniform
in the native classical stage, with no global gray subtraction of size 1/L.

The physical product containing Delta k Delta g_i and the finite
observer-copy adaptation are distinct remaining terms. H6--H12 do not
give them a favorable sign or a small bound merely by terminology.
Any actual-law optimization of the new covariance must use its own
raw averaged objective. No target closure is claimed here.
