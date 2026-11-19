# OFD32: coefficient differences with logarithmic noise scores

Date: 2026-11-19 UTC. Author: `/root`.
Status: auxiliary analytic lemma, independent audit requested. The stated noise hypotheses are explicit. Their application to the hard-cap observer is being checked separately; no native current is closed here.

## 1. Noise hypotheses and one fixed bounded feature

Let k be a strictly positive C1 probability density on R^n, with k and its first derivatives bounded. Suppose that, for structural constants C0,C1,b>0,

`|grad log k(z)| <= C0 log(3+|z|)`,

`integral exp(b|z|) k(z) dz <= C1`.                         (OFD1)

Let X have any probability law mu, let Z have density k independently, and put Y=X+Z. Let beta(X) be a measurable feature in a real Hilbert space with norm at most B. Define

`P(y)=integral k(y-x)mu(dx)`,

`bbar(y)=E[beta(X)|Y=y]`,

`J=E||beta(X)-bbar(Y)||^2`, `0<=J<=B^2`.                    (OFD2)

The last upper bound follows from the variance identity, and the pointwise squared feature difference is at most `4B^2`. Assume B>0; the zero feature is trivial. Below constants may depend on (OFD1), n and B, but never on mu or on the feature's number of coordinates.

There is a finite structural exponent m>=1 and a constant A>B^2 exp(m+1) such that, for every |e|<=1,

`integral min(P(y),P(y+e)) ||bbar(y+e)-bbar(y)||^2 dy`

`          <= C |e|^2 J [log(A/J)]^m`.                     (OFD3)

At J=0 the right side is defined as zero. No ratio of output densities is assumed, and no density of the original mu is required.

The gradient version has the sharper modulus

`integral P(y)||grad bbar(y)||_HS^2 dy`

`          <= C J [1+log log(A/J)]^2`.                     (OFD4)

For every p>1 these estimates remain valid with P replaced by P^p, or the minimum by its pth power, after multiplying the right side by `||P||_infinity^(p-1)`, whenever that norm is finite. This factor must be retained.

## 2. An exact two-output inequality

Write k=k(y-x), k'=k(y+e-x), P=P(y), P'=P(y+e), b=bbar(y), b'=bbar(y+e). Since `integral(beta-b)k mu=0`,

`P'(b'-b)=integral (beta-b)(k'-k)mu`.

Hilbert-space Cauchy--Schwarz with the positive weight k' gives

`P'||b'-b||^2 <= integral ||beta-b||^2 (k'-k)^2/k' mu`.     (OFD5)

On the set `P'<=P`, the left side is the desired minimum. The right side is

`integral ||beta-b||^2 k R_e(y-x)mu`,

where

`R_e(z)=(k(z+e)-k(z))^2/[k(z)k(z+e)]`

`       =2 cosh(log k(z+e)-log k(z))-2`.                   (OFD6)

On the complementary output set, interchange the two outputs and use -e. Integrating and enlarging these two output sets therefore bounds the left side of (OFD3) by two expectations of the form

`E[A(X,Z) R_(+/-e)(Z)]`,

where `0<=A<=4B^2` and `E A=J`. The expectations use the genuine independent noise Z and the same posterior variance J. The argument has not compared P at an intermediate point on the segment.

## 3. Paying the unbounded score by the variance loss

For r=|e|<=1, integrate (OFD1) along the segment to obtain

`|log k(z+e)-log k(z)| <= C r log(4+|z|)`.

The elementary inequality `2 cosh q-2<=q^2 exp(|q|)` gives

`R_e(z) <= C r^2 [log(4+|z|)]^2 (4+|z|)^C`

`       <= C r^2 (4+|z|)^m`,                             (OFD7)

after choosing one finite integer m larger than the displayed power plus two. All constants are independent of r<=1.

For any random variable A with `0<=A<=4B^2`, `E A=J`, split at `|Z|<=R`. The exponential moment in (OFD1) implies

`E[A(4+|Z|)^m] <= J(4+R)^m+C exp(-b R/2)`.

Choosing `R=C'[1+log(A0/J)]`, with A0 sufficiently large and C' fixed, proves (OFD3). This uses only the noise marginal; A may depend arbitrarily on X and Z. If J=0, A vanishes almost surely, and the same result follows directly from (OFD5).

For the gradient, differentiation of the convolution and quotient gives

`grad bbar(y)=E[(beta(X)-bbar(y)) grad log k(Z)|Y=y]`.

Differentiation is legitimate locally in the distributional sense and almost everywhere: (OFD1) gives an integrable noise derivative, while the bounded feature and finite measure allow convolution differentiation. The strictly positive smooth P permits division. Conditional Cauchy--Schwarz, then integration, yields

`integral P ||grad bbar||^2 <= E[A |grad log k(Z)|^2]`.     (OFD8)

Now use `|grad log k(Z)|^2<=C [log(3+|Z|)]^2`. The same truncation with `R=C'[1+log(A0/J)]` gives the logarithm of a logarithm in (OFD4), while its complement is at most C J by the exponential moment. This proves both conclusions. Smooth approximation can be used if an everywhere classical representative of the observed feature is desired.

## 4. A fixed-feature logarithmic-age consequence

Suppose a family K_h^a has the half-amplitude identity `K_h^a=K_h^(a/2)*K_h^(a/2)`, the exact kinetic scaling of CBF32, the noise hypotheses above in the normalized coordinates uniformly for the fixed amplitudes a/2 and a, and the convolution factor

`K_(Lh)^(a/2)=K_h^a * J_h`, with J_h a probability.        (OFD9)

Fix ONE probability prior mu and ONE bounded feature beta throughout the age calculation. Let

`V_a(h)=integral P_a(h,y)||b_a(h,y)||^2dy`,

`j(h)=V_(a/2)(h)-V_a(h)>=0`.

The half-amplitude convolution identity makes j(h) exactly the posterior variance loss in (OFD2), using the already observed half-amplitude prior and feature. Jensen applied to (OFD9) gives

`V_a(h)>=V_(a/2)(Lh)`.

Thus, for 0<delta<H,

`integral_delta^H j(h) dh/h <= B^2 log L`.                (OFD10)

The right side comes from the two actual endpoint age strips. No monotonicity in h beyond the displayed convolution order is assumed. If the strips overlap, the same upper bound follows by nonnegativity and `V<=B^2`.

Put `N=log(H/delta)` and `Omega(j)=j[log(A/j)]^m`. With the stated large A, Omega is increasing and concave on `[0,B^2]`, with Omega(0)=0. Jensen in logarithmic age yields, when N>=log L,

`integral_delta^H Omega(j(h)) dh/h`

`       <= B^2 log L [log(A N/(B^2 log L))]^m`.            (OFD11)

When N<log L, use the direct bound `N Omega(B^2)`. In particular the finite-displacement score price grows only as a power of `log(2+N)`, rather than as a power of the finest age delta. For the gradient, `j[1+log log(A/j)]^2` is also increasing and concave on the same interval once A is enlarged: putting `l=log(A/j)>=2`, its second derivative has sign `-2 log(l)/l^2-2(1+log(l))/l<0`, while its first derivative is positive. The corresponding bound for N>=log L is

`B^2 log L [1+log log(A N/(B^2 log L))]^2`.                (OFD12)

The normalized displacement in (OFD3) is `|Delta_h^(-1)e|`, where `Delta_h(x,v)=(h^(1+1/sigma)x,h^(1/sigma)v)`. The derivative frame in (OFD4) is correspondingly `(h^(1+1/sigma)grad_x,h^(1/sigma)grad_v)`. These scale factors remain in any physical application.

For the p-weighted form, `||P_a(h)||_infinity^(p-1)<=C^(p-1) h^(-d(1+2/sigma)(p-1))`. A varying fine age therefore requires a compatible choice of p. This term has not disappeared into a constant.

## 5. Exact scope

This gives a same-prior, same-feature replacement for the bounded relative-score input, and a direct minimum-density finite-displacement estimate. It accommodates a Hilbert-valued feature with any fixed finite total mark weight. It does not sum infinitely many changing physical mark channels, differentiate a feature through physical time, or control the signed coefficient--label current in NBC32. A successful application must still retain all native source and boundary terms and use the true physical mark at every receiving point.
