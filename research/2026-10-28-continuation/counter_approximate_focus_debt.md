# Dense approximate focal resets must pay a nonvanishing actual drift or noise budget

Date: 2026-10-28. Author: /root/counterprobe.
Status: auxiliary theorem; independent reconstruction requested.
This is a quantitative extension of counter_bv_focal_rigidity.md. It rules
out a specific proposed passage from singular endpoints to singular
physical-time occupation, not the unrestricted Hölder target.

## FDB1. Actual-law theorem

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, T>0,
0<beta<min(1,sigma), and M<infinity. Let (X,V) be an actual conservative
kinetic law with X'=V, zero symmetric-truncation velocity drift, no
continuous velocity martingale, and even predictable jump density
between lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma). Assume

    E|V_0|^beta <= M.                                  (FDB1.1)

Let C be a predictable càdlàg d-by-d matrix process of pathwise bounded
variation on [0,T]. Continuous adapted BV matrices and deterministic BV
reset schedules are included. Set

    Y_t=X_t+C_t V_t,
    F_t=integral_0^t V_r dr+integral_(0,t] (dC_r)V_(r-),
    A=E integral_0^T ||C_t||^sigma dt,
    D=E TV_[0,T](F).                                   (FDB1.2)

The matrix norm is the Euclidean operator norm; all variations of F
are Euclidean vector variations. If A or D is infinite the following
claim is interpreted trivially. There is a positive constant

    c=c(d,sigma,lambda,Lambda,T,beta,M)>0

such that

    A+D >= c.                                         (FDB1.3)

More strongly, there are structural a_0,delta_0,p_0>0 such that

    A<=a_0 implies P(TV_[0,T](F)>delta_0)>=p_0.         (FDB1.4)

In particular there is no family with the same structural and initial
moment bounds for which A_n ->0 and TV(F_n)->0 in probability. This
stronger formulation remains informative when E TV(F) is infinite.

F is the explicit finite-variation term in the product formula. Its
predictable jumps at clock resets are counted at their FULL size.
We do not identify it with the canonical truncated drift of Y at such
jumps, and do not discard those resets as exceptional physical times.
A_n measures the actual jump activity of the focal projection. Therefore
a scheme whose focal coefficient is small for almost all physical times
cannot simultaneously retain the driftless KES mechanism with negligible
reset error.

No uniqueness, Markov law, density, or conditional factorization is used.

## FDB2. The product identity, including predictable reset jumps

A càdlàg predictable BV process has its jumps on a countable union of
predictable stopping-time graphs. The velocity jump compensator has
absolutely continuous physical-time marginal; hence V has no jumps on
such graphs, almost surely. Thus [C,V] is zero: continuous C has finite
variation and no continuous quadratic covariance, while Delta C Delta V
is zero also at its predictable jumps. Integration by parts gives

    Y_t-Y_0 = Z_t+F_t,
    Z_t=integral_0^t C_(r-) dV_r.                      (FDB2.1)

Here Z_0=0. This is a semimartingale integral and does not presume a full
first moment of the stable velocity. Its jump measure is the image of
the velocity jump measure under w -> C_(r-)w, with zero marks removed.
For the truncation h(z)=z 1_{|z|<=1}, its correction

    integral [h(C_(r-)w)-C_(r-)h(w)] K_r(w)dw

is zero by oddness. The integrand is absolutely integrable after the
usual localization on C: it vanishes near zero and is integrable away
from zero. Thus Z has zero truncation drift and no continuous
local-martingale part. C may be singular, random, rapidly varying,
or dependent on the full past; no inverse is required.

## FDB3. Small transformed-noise budget gives a nearly constant focal process

For every u>0, the stable upper bound and polar integration give

    integral 1_{|Cw|>u} K_r(w)dw
        <= c_d,sigma Lambda ||C||^sigma u^(-sigma),

    integral |Cw|^2 1_{|Cw|<=u} K_r(w)dw
        <= c_d,sigma Lambda ||C||^sigma u^(2-sigma).    (FDB3.1)

For the second inequality use
|Cw|^2 1_{|Cw|<=u} <= min(||C||^2|w|^2,u^2).
These bounds do not assume an invertible matrix. Splitting the actual
Z jumps at u/2, counting the larger jumps by their compensator, and
using Doob's inequality on the small compensated jump martingale yields

    P(sup_(t<=T)|Z_t|>u) <= C A u^(-sigma).             (FDB3.2)

Changing the compensation cutoff introduces zero drift because the
push-forward intensity is even. All bounds first hold after stopping
and then pass by localization. The finite expectation in A pays the
small-jump bracket and the large-jump count directly.

Write d_r(x,y)=min(1,|x-y|/r). For any kappa>0, outside events with total
probability at most

    P(TV(F)>kappa r)+C A/(kappa r)^sigma,

one has TV(F)<=kappa r and sup|Z|<=kappa r. Equation (FDB2.1) then gives,
simultaneously for all s,t,

    d_r(Y_t,Y_s)<=3 kappa.

Consequently, with q_F(u)=P(TV(F)>u),

    E d_r(Y_t,Y_s)
       <=3 kappa+q_F(kappa r)+C A/(kappa r)^sigma.        (FDB3.3)

This estimates one actual law; it is not a comparison with a frozen
coefficient or a presumed independent noise.

## FDB4. Uniform velocity moments and the occupation error CV

The stable upper bound gives, by the same large/small jump split,

    P(sup_(t<=T)|V_t-V_0|>R)<=C T R^(-sigma).

Integration of its minimum with one proves

    E sup_(t<=T)|V_t|^beta <= M_T,
    M_T=C(d,sigma,Lambda,T,beta)(1+M).                  (FDB4.1)

This uses beta<sigma and beta<1; no full stable first moment is used.
For eta,R,r>0, split the actual occupation into ||C_t||<=eta,
|V_t|<=R, and the two complementary events. Markov's inequality gives

    (1/T) E integral_0^T d_r(C_t V_t,0)dt
       <=eta R/r + A/(T eta^sigma)+M_T/R^beta.          (FDB4.2)

This remains valid without a uniform bound on C and without independence
of C and V. It is why small time-integrated transformed-noise activity,
rather than uniform smallness of C, is enough.

The bounded metric obeys the triangle inequality, and X=Y-CV. Thus

    S_X(r):=(1/T^2) E integral_0^T integral_0^T
                            d_r(X_t,X_s)ds dt

satisfies

    S_X(r) <= 3 kappa+q_F(kappa r)+C A/(kappa r)^sigma
             +2 eta R/r+2 A/(T eta^sigma)+2 M_T/R^beta. (FDB4.3)

## FDB5. Actual stable production forces positive two-time spatial spread

There are structural p>0 and b>0 such that for all deterministic s<t
with delta=t-s,

    P(|X_t-X_s| >= b delta^(1+1/sigma) | F_s)>=p.       (FDB5.1)

A direct selected-original-jump construction proves this uniformly even
for history-dependent coefficients. Put A_delta=delta^(1/sigma), fix a
unit vector e, and choose the F_s-measurable sign q with q e.V_s>=0.
Select the even finite original channel on small balls around
+A_delta e and -A_delta e. Suppress residual jumps larger than
epsilon A_delta using the bounded no-jump likelihood, exactly as in
FCR2 of counter_bv_focal_rigidity.md. Its density is bounded by
exp(C Lambda epsilon^(-sigma)), independently of delta.

Under this changed law require exactly one selected jump, with mark
within eta A_delta of q A_delta e, during
[s+delta/8,s+delta/4], and no other selected jump. The probability is a
structural q_E>0 independent of epsilon. The small residual has expected
maximal squared displacement at most
C Lambda epsilon^(2-sigma) A_delta^2.
Choose epsilon so small that the probability of its supremum exceeding
eta A_delta is at most q_E/2. The conditional union bound gives a joint
event of probability at least q_E/2 under the changed law and hence a
structural positive probability under the original law.

On that event the ballistic contribution delta q e.V_s is nonnegative.
The selected mark contributes at least
(3/4)(1-eta) delta A_delta to q e.(X_t-X_s).
The integrated small residual contributes an error at most
eta delta A_delta. For eta<1/8 the total is at least
(1/2)delta A_delta. Thus (FDB5.1) holds, for example with b=1/2.
The sign may depend on the initial state; all rate and likelihood bounds
are uniform in that sign. No future path factorization is used.

Choose

    r=b(T/2)^(1+1/sigma).

For s in [0,T/4] and t in [3T/4,T], delta>=T/2. Integration of
(FDB5.1) over this rectangle proves

    S_X(r)>=p/16.                                     (FDB5.2)

## FDB6. The positive debt bound and the precise obstruction

Combining (FDB4.3) and (FDB5.2) gives the explicit family of inequalities

    p/16 <= 3 kappa+q_F(kappa r)+C A/(kappa r)^sigma
            +2 eta R/r+2 A/(T eta^sigma)+2 M_T/R^beta.  (FDB6.1)

First choose kappa so small that 3 kappa<p/128. Then choose R large
enough that 2 M_T/R^beta<p/128. Finally choose eta so small that
2 eta R/r<p/128. These choices depend only on the displayed theorem
parameters. The three free terms sum to less than 3p/128, while the
left side is 8p/128. The remaining positive linear combination of A and q_F(kappa r)
is therefore bounded below by 5p/128. Taking a_0 small enough that
the A terms sum to at most p/128 gives q_F(kappa r)>=p/32 whenever
A<=a_0. This proves (FDB1.4), with delta_0=kappa r and p_0=p/32.
Finally q_F(kappa r)<=D/(kappa r) when D is finite, giving (FDB1.3).

For a deterministic sawtooth clock with interval lengths tending to
zero, ||C|| is small except at its resets, so A can tend to zero.
The theorem shows that its actual predictable reset contribution F
cannot disappear in total variation. Smoothing those resets does not
help. The same conclusion holds for predictable, state-dependent
matrix schedules under the stated moment bound. One cannot create
a physical-time singular carrier by replacing each tiny interval by
an independent endpoint KES lift and silently ignoring the cumulative
reset term.

This does not prove overlap of tagged spatial occupations. A nonvanishing
focal drift might itself be controllable by some genuinely new argument,
and a non-focal construction may avoid this representation. The exact
Hölder target remains unresolved. The next admissible counterprobe must
retain that drift/reset term, or develop a direct full-phase mechanism.

