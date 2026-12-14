# Independent audit of HEB37: height entropy and localized births

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/root_height_entropy_weighted_feature_births.md`,
exact Git blob `409c6acb61ab795dba246e54fb716c549246991e`.
Verdict: **NO_GAP_FOUND in the stated actual-law weighted-birth and
phase-product estimates**. The localized feature/kernel product and
signed covariance-copy adaptation remain outside the result.

I read the complete candidate and re-read the complete PGC35 source
`d51f6af0382a6a33828fdc439d07c9addbe04fd8` in this window. Its matched
audit `80b91d9b118cb35215c0cd1029a93376a3f517d7` and the complete DCC
and ACP sources were read earlier in this run. In particular PGC P5--P7
pay BOTH original curvatures and BOTH absolute material/generator
actions on the pooled actual law. One must not replace that fact by
an individual wrong-color height bound, which would cost H.

## Convex cutoff and one-sided scalar estimate

For t=1-h/L, the convex remainder of t_+^2 is at least the square of
the positive-part increment. If the source t>=0 and receiver t'<0,
the remainder is t^2-2tt'>=t^2. If the source is nonpositive and the
receiver positive, it is exactly (t')^2. The other two cases are
immediate. Multiplication of A h<=-eta-delta J by the nonpositive
height derivative gives the remaining favorable source. Thus H3 is
valid, including inactive-source births. The C1,1 cutoff has a full
quadratic small-mark remainder for sigma<2; no generator of the
unsquared positive part is needed.

For H4, scale f by L and put b=1-u/L in [0,1]. Both the numerator
and the entropy Bregman remainder gain the SAME factor L. On [0,2],
phi''=(x+2)/(1+x)^2>=4/9 and the cutoff derivative has magnitude at
most two. Hence B_phi>=2|y-x|^2/9, while the numerator is at most
2|y-x|^2, giving ratio at most nine.

The only nonzero cases not covered by that interval have one argument
at most b<=1 and the other above two. If the SOURCE x is the large
one, the correct one-sided remainder is
int_y^x(t-y)phi''(t)dt. On its upper half it is at least
Delta^2/[4(1+x)], which is at least Delta/12 because
(x-y)/(1+x)>=1/3. The numerator is at most Delta. For a small source
and large receiver, the short interval stated in the note gives at
least Delta min(Delta,1)/9, against numerator at most
Delta min(Delta^2,1). Thus the uniform constant twelve is valid in
the source direction. No reverse-row or receiver-symmetry operation
enters this proof.

## Fixed-H cancellation and the weighted source ledger

Complementarity gives the EXACT identity
sum_i psi_L(f_i)=psi_L(H)+psi_L(D). H is fixed while Dynkin is
applied; its H-sized constant cancels between the two endpoints.
The terminal remainder is bounded above by
E D log(1+H/L), and the initial remainder has a favorable sign.
The source derivative is bounded by 1+log(1+H/L), so PGC's absolute
action budget proves H6. The receiving Bregman terms are individually
nonnegative. This proof does not subtract two unrelated large errors.

The cutoff is decreasing, so -Delta f_i Delta g_i>=0 mark by mark.
H4 controls it by the one-sided entropy remainder at the actual
sender. This gives H7 under the source-dependent q without any
source/receiver symmetry. The actual buffer has no jump increment;
its time derivative remains inside A g_i throughout.

In the product identity for f_i g_i, integrate f_i A g_i exactly.
The terminal sum is at most D, the initial sum has a favorable sign,
and the other two terms are controlled by absolute A f_i and H7.
This proves H8; its left side is nonnegative by H3. The global
relations c<=f_0/H and 1-c<=f_1/H follow from f_0+f_1>=H. Therefore
omega(c)<=f_i/H for EACH i, and H9 follows even at a source where
g_i=0 but its receiving birth A g_i is positive.

## Full receiving products and the covariance coefficients

Whenever Delta g_i is nonzero, one endpoint has f_i<L and hence the
other cap equals H. If that other cap is H at both endpoints, its
increment vanishes. Otherwise the opposite endpoint has f_i=H,
so |Delta f_i|>=H-L>=H/2 and |Delta f_j|<=H. This proves the exact
factor 3/(2H) in section 5 without dropping a large receiver.
H7 and H6 then pay the absolute full q product in H10.

The map U=(1-c)(1-g_0)+c g_1 is Lipschitz with coefficient one in
each displayed variable on 0<=c,g_i<=1, g_0+g_1<=1. Equivalently its
exact receiving increment has a coefficient G'-1 on Delta c, with
absolute value at most one. Thus H11 is H10 plus ACP's true contrast
energy. Integrating a translated convolution kernel of mass at most
one preserves these absolute estimates; a bounded output coefficient
only adds its supremum norm.

Finally, the coefficients in H12 are exact:
(r-c)(1-c)=r(1-c)-omega(c) and
c(c-r)=(1-r)c-omega(c). The two first terms are favorable by H3,
and H9 pays the remaining error. Other A c, Gamma(c,G), and
Delta c Delta U terms have precisely the bounds already verified.
Nothing in this calculation signs Delta k Delta g_i or the bilinear
finite-copy adaptation. No correction to the frozen candidate is
requested.
