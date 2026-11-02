# The exact path entropy budget of the logarithmic age mixture

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: actual same-source path-space benchmark; independent audit
requested. It does not identify an observed spatial entropy with the
path entropy.

## LPE1. Entropy of the normalized mixed age density

Write H=log(1/h), 0<h<exp(-2), and use LAM's exact age density

    k_h(u)=[exp(-u)-exp(-u/h)]/(H u),    u>0.

This is the law of A E, where log A is uniform on [-H,0] and E is
an independent unit exponential random variable. Set
c_log=integral_0^infinity exp(-u)log u du, a finite universal constant.
Then

    E log(AE)=-H/2+c_log,
    E(AE)=(1-h)/H.

With c_h=h^(-1)-1, write

    log k_h(u)=-log H-log u-u+log(1-exp(-c_h u)).

The remaining expectation equals

 (1/H) integral_0^infinity exp(-z/c_h)
                  (1-exp(-z))log(1-exp(-z)) dz/z.

The integral is bounded absolutely uniformly in h: its integrand is
O(|log z|) near zero and O(exp(-z)/z) at infinity. Consequently

    integral_0^infinity k_h log k_h
                    =H/2-log H-c_log+O(1/H).      (LPE1)

For any fixed delta>0, the absolute entropy tail over u>=delta is
O_delta((1+log H)/H). This follows directly from the displayed
formula and k_h(u)<=exp(-u)/(H u). Therefore a fixed terminal margin
does not change either divergent term in LPE1.

## LPE2. The actual shot noise has only a bounded mixing correction

Use the SAME finite-A accepted births as LAM/OWC, with birth times
r_i and weights 0<=b_i<=2^(-i), where i is the chronological A count.
In particular B=sum_i b_i<=1 and

    sum_i b_i |log b_i|<=C

pathwise, including fractional acceptance and 0 log 0=0. Define

    Y_h(t)=sum_(r_i<=t) b_i k_h(t-r_i).

The kernels in this sum include their time-support indicators and
are truncated only by the fixed observation horizon. Superadditivity
of x log x gives the lower bound

 int Y_h log Y_h
   >=sum_i b_i int k_i log k_i
                           +sum_i b_i log b_i int k_i.

For the upper bound, if B>0 apply convexity with weights b_i/B:

    Y_h log Y_h<=sum_i b_i k_i log k_i+Y_h log B.

Since B<=1, its integral is at most sum_i b_i int k_i log k_i.
Each kernel mass is at most one, so the lower correction is bounded
below by sum_i b_i log b_i>=-C. The two sides differ by at most this
fixed constant. No independence between birth times is used, and no
random-count entropy bound is required.

Assume the accepted source is confined to the same compact time
interval with fixed positive terminal margin used in RSE. Let
L_source=E sum_i b_i>0. By LPE1 and its uniform tail estimate,

    E int_0^T Y_h(t)log Y_h(t)dt
          =L_source[H/2-log H]+O(1).               (LPE2)

The constants depend on the fixed source margin and horizon, not h.

## LPE3. Actual whole-reference perspective and scope

The logarithmic mixed recent payoff is exactly Z_[h]=Y_h. Its actual
whole path weight G_t=2-W_t lies in [1,2]. For every z>=0 and such G,

    -(1+log 2)z<=G psi(z/G)-z log z<=G.

The integrated expected recent mass is bounded by L_source. Thus
the actual whole-reference path entropy satisfies

    integral_0^T E[G_t psi(Z_[h](t)/G_t)]dt
          =L_source[(1/2)log(1/h)-log log(1/h)]+O(1). (LPE3)

The logarithmic mixture halves the leading path logarithm relative
to the single exponential-age OWC benchmark, while preserving a
diverging budget. This is not an upper or lower identification of
the current spatial entropy: common observation may discard path
information. In particular no rate of the RSE spatial divergence is
inferred from LPE3, and no missing age-current face is supplied.
