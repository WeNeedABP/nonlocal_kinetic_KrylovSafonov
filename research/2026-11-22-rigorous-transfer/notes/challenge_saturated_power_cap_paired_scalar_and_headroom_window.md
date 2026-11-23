# The saturated power cap leaves a positive paired current outside a headroom window

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **SCW35**. Status: exact auxiliary scalar completion; independent audit requested. No Gaussian Fisher or target closure is inferred.

## 1. The actual constrained scalar from FPC

Use the complete field current FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`, exact **344dcc32223b4817dd9fc03417fe81426c4461f4**, in particular F15--F17. At an active source set u=u_i in (0,1], k>=4, w_i=u^k, and let phi>0 be the actual backprojected colored Euler test. Its normalized true receivers satisfy

    0<=r_+,r_-<=1/u,
    s_+=phi(z+Lw)/phi(z),    s_-=phi(z-Lw)/phi(z).

After dropping only the NONNEGATIVE paired-curvature reserve, the normalized bracket is bounded below by

    inf_(0<=r_+,r_-<=1/u)
       [s_+r_+^k+s_-r_-^k-2-k(r_++r_--2)].         (S1)

The factor outside this bracket is `q u^k phi/2`. No independently selected receiver test is substituted. Dropping the reserve makes the following statements valid for every nonnegative reserve in FPC.

Write ell=-log u and M=exp(ell). Define

    psi_(k,M)(s)=min_(0<=r<=M)[s r^k-1-k(r-1)].     (S2)

The minimizer is `min(M,s^(-1/(k-1)))`. Therefore

    psi_(k,M)(s)
      =M^k s-1-k(M-1),                 s<=M^(-(k-1)),
      =(k-1)[1-s^(-1/(k-1))],          s>=M^(-(k-1)).             (S3)

Both formulas and their first derivatives agree at the threshold. As a function of log s, psi is increasing and has derivative at most M:

    0<=d psi_(k,M)(exp(y))/dy<=M.                   (S4)

Indeed the derivative is `M^k exp(y)` below the threshold and `exp(-y/(k-1))` above it, with common maximum M at the threshold. This bound is useful because it does not grow exponentially with a large test ratio.

## 2. Exact reciprocal pair and the saturated source

For z>=0 set

    F_(k,ell)(z)=psi_(k,M)(exp(z))+psi_(k,M)(exp(-z)),
    h=(k-1)ell.

Then S3 gives the exact formulas

    F_(k,ell)(z)=-2(k-1)[cosh(z/(k-1))-1],                  0<=z<=h,

    F_(k,ell)(z)=(k-1)[1-exp(-z/(k-1))]
                  +exp(k ell-z)-1-k[exp(ell)-1],          z>=h.   (S5)

At an EXACTLY saturated source, ell=0, this becomes

    S_k(z):=F_(k,0)(z)
        =(k-1)[1-exp(-z/(k-1))]+exp(-z)-1.           (S6)

Its derivative is `exp(-z/(k-1))-exp(-z)`, so S_k(z)>0 for z>0 and k>2. Its quadratic coefficient at zero is `(k-2)/(2(k-1))`. For k>=4,

    z^2/12<=S_k(z)<=z^2/2,        0<=z<=1,
    S_k(z)>=1/12,                z>=1,
    lim_(z->infinity) S_k(z)=k-2.                  (S7)

For the first lower bound, on [0,1] the derivative is at least `(2/3)exp(-1) z`; integrate and weaken the constant. The upper bound follows from `S_k'<=1-exp(-z)<=z`. Monotonicity gives the second line.

Thus the true upper receiver constraint changes the sign of the reciprocal pair at saturation. The unconstrained completion in FPC18 would instead be negative. The positive quantity in S6 is bounded as z tends to infinity for fixed k: it is not a full quadratic score at arbitrarily large ratios.

## 3. A uniform shrinking-window estimate

For every k>=4 and 0<=h=(k-1)ell<=1/96,

    F_(k,ell)(z)
       >=(1/2)S_k(z)-2 z^2 1_(0<=z<=48h),      z>=0.            (S8)

The constants in this display are independent of k. Here is a direct proof.

If z<=h, the first formula in S5 and h<=1/96 give
`F>=-z^2`, while S_k/2<=z^2/4; the stronger estimate from the exact cosh coefficient, namely `F>=-z^2/2` for k>=4 in this range, gives the asserted bound with room to spare.

If z>=h, subtract S6 from the second formula in S5:

    F-S_k=exp(-z)[exp(k ell)-1]-k[exp(ell)-1].       (S9)

Since `exp(k ell)-1>=k[exp(ell)-1]`, and
`k[exp(ell)-1]<=2h` in the stated range,

    F>=S_k-2h min(z,1).                            (S10)

For h<=z<=48h this is at least S_k/2-2z^2. For 48h<=z<=1, S7 implies `2hz<=S_k/2`. For z>=1, `2h<=1/48<=S_k/2`. These cases prove S8.

Consequently the negative correction to a fixed fraction of the saturated scalar is confined to the actual headroom window

                         |z|<=48(k-1)log(1/u).      (S11)

It is not correct to replace that correction pointwise by a coefficient tending to zero times S_k. Fix k and take z=h/2 as ell decreases to zero. Then

    F_(k,ell)(z)/z^2 -> -1/(k-1),
    S_k(z)/z^2 -> (k-2)/(2(k-1)).                   (S12)

Small headroom makes the window narrow, but the unfavorable relative quadratic coefficient inside that window persists. An actual-prior or actual-law estimate is needed to show that this window is harmless.

## 4. The exact Gaussian-backprojection correction

For the actual positive Gaussian backprojection phi=K_Gamma^* v_i, log-semiconvexity gives, with h_w=Lw,

    log s_++log s_->=-b_w,
    b_w=h_w^T Gamma^(-1)h_w.                       (S13)

This follows from the usual posterior covariance formula for the Hessian of log phi; it remains true for a positive measurable Euler test whenever the backprojection is finite. Set

    z_w=(1/2)|log s_+-log s_-|.

Monotonicity and S4 show

    psi_(k,M)(s_+)+psi_(k,M)(s_-)
                    >=F_(k,ell)(z_w)-M b_w.        (S14)

If the average logarithm is nonnegative there is no loss. Otherwise shift both logarithms upward to zero average; the total shift is at most b_w and the logarithmic Lipschitz bound is M. Thus, on h<=1/96, the actual active FPC bracket, including any retained nonnegative paired reserve, is at least

    (1/2)S_k(z_w)
        -2 z_w^2 1_(z_w<=48h)-exp(ell)b_w.         (S15)

The full source prefactor remains `q u^k phi/2`. On the near-saturation part, `u^k exp(ell)<=exp(1/[96(k-1)])u^k`; hence the Gaussian leverage term there has the ordinary Euler mass identity `int u_i^k phi_i dmu=pE`, up to this fixed factor. This statement is local to that near-saturation part; it does not discard the complementary sources.

S15 is an exact finite-mark lower bound. Integrating its positive term over marks supplies a capped/log-ratio action. It has NOT been identified with the full observed Gaussian Fisher required by the negative covariance-copy derivative. In particular S7 forbids treating it as a globally quadratic score without another argument.

## 5. What can be paid from the pooled headroom, and what remains

At a source active for color i, `1-u_i=D/H`. Thus PGC pays its ordinary headroom mean. A useful SAME-observation inequality, proposed by `/root`, is the following. If 0<=b_i=K[w_i a_i mu]<=K[w_i mu]=a_i^obs with 0<=a_i<=1 and `int w_i a_i dmu<=epsilon_i`, then

    int R b_i/a_i^obs
      <=int P^(1-2p)b_i^p(a_(1-i)^obs)^p
      <=M_mu^(1-p)epsilon_i^p.                    (S16)

The first inequality uses `b_i/a_i^obs<=1`, and the second is Holder with nonnegative exponents summing to one. Bounded or damped powers of `(k-1)log(1/u_i)` can be placed in a_i. Their ordinary source masses are bounded by a constant depending on k times `E D/H`.

This pays a static Euler-weighted headroom error. It does not, by itself, integrate the shrinking-window term in S15 over all small marks and all observation ages, nor does it show that the window contributes a small multiple of the SAME Fisher. A bound proportional to epsilon_i^p divided by the terminal age is not integrable at that face. The positive source material growth forced by a steep near-saturated field, the complete PGC source, or a strict same-prior comparison must be retained for that further step.

The variable-power KL identity is being written separately by `/root/original_communication`; it is not duplicated here. The present result records the exact cap improvement, its genuine narrow bad window, and the two distinct remaining interfaces: integrated headroom payment and comparison of the retained positive action to the actual covariance copy.
