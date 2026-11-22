# All Gaussian log-loss moments and polynomial noise scores at the critical scale

Date: 22 November 2026 UTC. Author: `/root/contact_envelope`.
Identifier: **GLM35**.
Status: **proved auxiliary theorem; independent audit requested**.

GSV35 pays true Shannon entropy over all velocity scales. GCS35 pays
its second original-Gaussian-noise moment by an exact dilation identity.
The argument below pays EVERY fixed finite log-loss moment and EVERY
polynomial original-noise moment with the same source action. It also
gives all fixed-order posterior and conditional-coefficient derivatives
at their critical velocity weights. It does not introduce spatial
smoothing or replace the original physical carrier.

## 1. One fixed original prior and the theorem

Let mu be a finite nonnegative measure on `(b,v,I)`, where the retained
base b may include the original `(t,x)` and other unchanged records,
`v in R^d`, and `I in {0,1}`. Let `0<=X(b,v)<=1` be Borel and assume

    X(b,v)=I at mu-almost every sender,
    D_X=int mu(db,dv,dI) int |X(b,v+w)-I| nu(dw)<infinity,
    nu(dw)=|w|^(-d-sigma)dw,                  0<sigma<2.        (L1)

Put `X_1=X`, `X_0=1-X`. Independently observe `Y=v+rZ`, with
`Z~N(0,Id)`, retaining b. Disintegrating over the base marginal gives
the two Gaussian density functions `u_(i,r)(b,y)`, their sum u_r,
and their true posterior `p_r=u_(1,r)/u_r`. Write

    p_(1,r)=p_r,          p_(0,r)=1-p_r,
    H_a(r)=int u_r sum_(i=0,1) p_(i,r)[-log p_(i,r)]^a,
                                                    a>=1,   (L2)
    W_k(r)=int mu(db,dv,dI) E_Z[
            |Z|^k (-log p_(I,r)(b,v+rZ))],           k>=0.   (L3)

Zero times a logarithmic infinity is interpreted by its limiting
value. If a color has zero mass at a base, its corresponding terms
are zero. Every integral is unnormalized.

For every fixed finite `a>=1` and `k>=0`,

    int_0^infinity H_a(r) r^(-sigma) dr/r <= C_a D_X,
    int_0^infinity W_k(r) r^(-sigma) dr/r <= C_k D_X.          (L4)

Constants depend on `d,sigma,a` or `d,sigma,k`, but not on the prior,
its moments, the mass of either color, or an implementation mesh.
In particular (L4) retains the ORIGINAL noise Z; it is not a Gaussian
moment assertion after conditioning on the output.

The same bound holds with the log loss in (L3) replaced by
`(I-p_r(b,v+rZ))^2`, because this is at most `-log p_(I,r)`.

## 2. The sourcewise logarithm has every finite scale moment

For `0<=f<=1`, put

    D_f(v)=int [1-f(v+w)]nu(dw),
    a(r)=P_r f(v),           q(r)=-log a(r),                  (L5)

where P_r is convolution with `N(0,r^2 Id)`. Assume `D_f(v)<infinity`.
The elementary bound `g_(r^2)(w)<=C r^sigma nu(w)` gives
`1-a(r)<=C r^sigma D_f(v)`, hence `a(r)->1` at zero. Gaussian
comparison gives `a(2r)>=2^(-d)a(r)`. In particular a(r)>0 for
every r and

    q(2r)<=q(r)+d log 2.

For every finite `a>=1`,

    int_0^infinity q(r)^a r^(-sigma)dr/r <= C_a D_f(v).       (L6)

Here is the complete dyadic step. Fix `r_0 in [1,2)` and write
`q_j=q(2^j r_0)`, `d_j=1-a(2^j r_0)`. If `q_j<=1`, then
`q_j^a<=q_j<=e d_j`. If `q_j>1`, let k<j be the LAST index with
`q_k<=1/2`; it exists since q_j tends to zero as j tends to minus
infinity. For `k<l<=j` one has `d_l>=1-e^(-1/2)`. With `n=j-k`,
the one-step bound gives `q_j<=1/2+n d log 2<=C_d n`. Therefore

    q_j^a <= C_(d,a) sum_(l<=j) (j-l+1)^(a-1)d_l.            (L7)

Multiplication by `2^(-j sigma)` and summation is legitimate by
Tonelli. The resulting geometric sum
`sum_(n>=0)2^(-n sigma)(n+1)^(a-1)` is finite. Integrating r_0
over `[1,2)` with `dr_0/r_0`, including its bounded scale weight,
proves that the left side of (L6) is at most a structural multiple
of `int (1-P_r f(v))r^(-sigma)dr/r`. The latter is exactly a
dimensional multiple of D_f(v), by the Gaussian scale identity.

No monotonicity of `P_r f(v)` is used. This is the polynomial-run
extension of GSV's last-crossing argument.

## 3. A negative-exponent Gaussian inequality

For `0<=f<=1` and r>0,

    E_Z[(P_(sqrt(3)r) f(v+rZ))^(-1)]
                              <=(P_(2r) f(v))^(-2).          (L8)

For completeness this is the same reverse-hypercontractive argument
as GSV, continued across exponent zero. Let Q_s be the OU semigroup
with correlation `exp(-s)`. Start its exponent at `p(0)=1/2` and
set `p(s)=1-(1/2)exp(2s)`. For a positive function bounded above
and below, Gaussian logarithmic Sobolev gives

    d/ds log ||Q_s g||_(p(s)) >=0

both for positive and for negative p(s). Indeed differentiation gives

    p'(s)/p(s)^2 * Ent((Q_s g)^p)/int (Q_s g)^p
       -(p(s)-1) int (Q_s g)^(p-2)|grad Q_s g|^2
                                      /int (Q_s g)^p.

The entropy bound is `Ent(h^p)<=p^2/2 int h^(p-2)|grad h|^2`.
Its multiplier `p'=2(p-1)<0` reverses the inequality and cancels
the second term. Continuity of the logarithmic norm at p=0 joins
the two ranges. At `s=log 2`, the correlation is 1/2 and p=-1.
Use `g(xi)=f(v+2r xi)` and `g^(1/2)>=g`. Then

    (int (Q_(log 2)g)^(-1) d gamma)^(-1)
             >=(int sqrt(g)d gamma)^2 >=(int g d gamma)^2,

Since `Q_(log 2)g(xi)=P_(sqrt(3)r)f(v+r xi)`, this is (L8).
One may instead read the preceding line directly as the reverse
norm inequality `||Q_(log 2)g||_(-1)>=||g||_(1/2)`.

Replace f by `(f+epsilon)/(1+epsilon)` and decrease epsilon to zero.
All inverse powers and logarithms converge monotonically, so (L8)
holds without a positive lower bound for f.

Let `L=-log P_(sqrt(3)r)f(v+rZ)` and `q=-log P_(2r)f(v)`.
Then `E exp(L)<=exp(2q)`, and for every fixed `a>=1`,

    E L^a <= C_a(q+q^a).                                  (L9)

If q<=1, use `L^a<=C_a(exp(L)-1)`. If q>1, integrate the tail
bound `P(L>s)<=min(1,exp(2q-s))`, splitting at s=2q. This proves
(L9), including the small-q linear gain.

## 4. True posterior log moments versus any decoder

For every finite a>=1, every binary probability p, and every binary
decoder d,

    sum_i p_i[-log p_i]^a
                  <=C_a sum_i p_i[-log d_i]^a.              (L10)

This is a comparison up to a constant, not an assertion that the
posterior minimizes the a-th power of log loss. To verify it, let
`q=min(p_0,p_1)<=1/2` and let t be the decoder's probability for
that minority color. The left side is comparable, with constants
depending on a, to `q(1+log(1/q))^a`.

If `t<=q^(1/(2a))`, the minority loss on the right is at least
`q(2a)^(-a)(log(1/q))^a`. Otherwise the majority contribution is
at least `(1-q)t^a >=q^(1/2)/2`, since `-log(1-t)>=t`.
The latter bounds `q(1+log(1/q))^a` up to a finite a-dependent
constant. Endpoint cases follow by limits. This proves (L10).

Apply (L10) to the actual posterior at each (b,y), using the ONE
decoder `d_i(b,y)=P_(sqrt(3)r)X_i(b,y)`. Integrate, apply (L9)
at each original sender with `f=X_I(b,.)`, and then use (L6) for
both q and q^a. All terms are nonnegative. This proves the first
inequality of (L4), for arbitrary base measures and color masses.

## 5. Polynomial ORIGINAL-noise weights use a wider true posterior

Fix r,b,y and abbreviate

    a_i=u_(i,r)(b,y),
    A_i=2^(d/2)u_(i,sqrt(2)r)(b,y),
    M=a_0+a_1,             N=A_0+A_1.

The Gaussian ratio gives an exact conditional exponential moment:

    E[exp(|Z|^2/4)|b,Y=y,I=i]=A_i/a_i>=1.                    (L11)

Thus, for every finite k>=0,

    E[|Z|^k|b,Y=y,I=i]
                    <=C_k[1+log(A_i/a_i)]^(k/2).            (L12)

For k>0 integrate
`P(|Z|^2>s|b,Y,I=i)<=min(1,(A_i/a_i)exp(-s/4))`.
The k=0 case is immediate. This explicitly keeps the change from
the original Gaussian to its posterior noise distribution.

We need the following scalar comparison. If `A_i>=a_i>=0` and
`s>=0`, then

    sum_i a_i log(M/a_i)[1+log(A_i/a_i)]^s
       <=C_s sum_i A_i[log(N/A_i)]^(1+s).                   (L13)

For a direct proof let `m=min(a_0,a_1)`, `n=min(A_0,A_1)`.
The minority term on the left is at most
`m[1+log(N/m)]^(1+s)`. For the majority term use
`a_major log(M/a_major)<=C m`; it has the same upper bound.
On the right, binary log-loss moments are comparable to
`n[1+log(N/n)]^(1+s)`. Since `0<m<=n<=N/2`, setting
`z=log(n/m)>=0` shows that their ratio is at most

    exp(-z)(1+z)^(1+s),

up to a harmless constant, and its supremum is finite. If m=0
the assertion is immediate. This proves (L13) without a lower
bound for a color or for its local density.

Combining (L12)--(L13), integrating the base and output, and using
degree-one homogeneity in the A_i gives the useful POINTWISE SCALE
comparison

    W_k(r)<=C_(d,k) H_(1+k/2)(sqrt(2)r).                    (L14)

The first part of (L4), followed by a change of scale, proves its
second part. This is the new step beyond GCS's second-moment
dilation identity. It does not differentiate a varying prior.

## 6. All fixed-order velocity posterior and coefficient scores

Here are two convenient consequences. Let beta be a velocity
multiindex with `|beta|=m>=1`. Write `U_r=p_r(1-p_r)` and interpret
expressions divided by U_r as zero on fibers with one absent color.
Then

    int_0^infinity r^(m-sigma)
                   int u_r |D_v^beta p_r| dr/r <= C_m D_X,        (L15)
    int_0^infinity r^(2m-sigma)
                   int u_r |D_v^beta p_r|^2/U_r dr/r
                                                   <= C_m D_X. (L16)

At each r let A_r be any bounded scalar or fixed finite matrix label
on the ORIGINAL latent prior, with norm at most L. It may depend
arbitrarily on r. Hold r fixed while differentiating its two colored
conditional means `A_(i,r)=E[A_r|b,Y,I=i]`, and set
`Delta_r=A_(1,r)-A_(0,r)`. For L>0,

    int_0^infinity r^(2m-sigma) int u_r U_r [
            |D_v^beta log u_r|^2
                +L^(-2)|D_v^beta Delta_r|^2] dr/r
                                                   <= C_m D_X. (L17)

The same bound holds for either conditional coefficient mean in
place of Delta_r. No derivative of a physical coefficient or of
the source label A_r is taken.

For clarity, these follow from elementary Gaussian quotient calculus.
Write `M_(i,j)=E[|Z|^j|b,Y,I=i]`. Hermite differentiation gives
relative density derivatives as conditional polynomials of degree
at most m in Z. Derivatives of a conditional mean or of log u_i
are finite sums of products of these conditional moments, whose
total degree is at most m. Conditional Holder followed by ordinary
Young bounds every such product by
`C_m(1+M_(0,m)+M_(1,m))` (one color suffices for a single mean).
For the posterior, write
`p=logistic(log u_1-log u_0)`. Every positive-order derivative
of logistic has the factor `U=p(1-p)` times a bounded polynomial
in p. Therefore

    r^m |D_v^beta p|<=C_m U(1+M_(0,m)+M_(1,m)).              (L18)

Squaring uses conditional Holder again and replaces m by 2m.
For the other two quantities the same statement holds without U
on its right side. Finally the exact reversed-weight identity is

    int u U(M_(0,j)+M_(1,j))
        =int mu E[(1-p_I(b,v+rZ))|Z|^j] <= W_j(r).           (L19)

Also `int u U<=H_1(r)`. Equations (L4), (L18)--(L19) prove
(L15)--(L17). Smoothness is only in observed velocity; the retained
base can be singular. Compact restrictions or conditional Gaussian
domination justify each positive-scale derivative, with nonnegative
limits proving the displayed global bounds.

## 7. Native use, provenance, and the remaining gate

For SCP35's exact saturated native classifier on the actual n or n+a
occupation, `D_X=O(alpha)`. Thus every fixed-order quantity above
has the same O(alpha) bound across ALL velocity scales, independently
of the balanced-law observation mesh. This strengthens the
polynomial Gaussian noise and coefficient-score resources; it is
not merely a bound at a selected scale comparable to that mesh.

The antecedents are GSV35, exact
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, its independent audit
**8e38c7a1be2a211733da5e9284a72bb0d6ce3664**, and GCS35, exact
**fc69b4205fd4ee37a6f6ac55bb3f653e0674971b**, audited at
**a027d33fdad931547539fd982cbee947901e126d**. NBS35's unequal-scale
logarithmic observation, exact
**a0620388323922da7b00e60b7ef0ff134a50977c**, helped isolate the
negative-exponent continuation used here. All source inequalities
needed for the new moment conclusions have been written above.

No bound uniform in the order m,k,a is asserted. In particular a
Gaussian exponential-noise weight is not obtained by summing these
finite-order estimates without checking their constants. The base
is retained throughout. Additional spatial convolution can create
new label information in velocity, so these estimates cannot be
assigned to a spatially blurred or refitted carrier by data
processing alone. The unrestricted kinetic Holder target and its
horizontal/physical-clock communication gate remain open.
