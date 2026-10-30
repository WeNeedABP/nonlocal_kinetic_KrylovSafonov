# A discounted logarithmic current gate and its birth-energy scale

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary derivation, independent audit requested.
The upper bound on the full signed current remains OPEN.

This is the logarithmic counterpart of DGC. Unlike simply sending its
power exponent to one, the proof below controls the negative logarithm
in the collision term directly. It shows why EWB's nonnormalized
O(1/h) birth-current energy has the correct scale for a logarithmic
gate, without a relative-power cap factor. No complete chronological
entropy estimate is asserted.

## DLG1. The actual populations and fixed Gaussian observation

Use DGC's actual whole population mu, fixed transverse source S_tr,
and discounted recent population n_h, or their compatible DBP version.
The exact equations, in the history-preserving sense, are

    T mu = c_mu + S_all,
    T n_h = c_nh + (S_tr-n_h)/h,
    h n_h <= mu,                    T=partial_t+v.grad_x.    (DLG1)

Here c_mu and c_nh denote their actual collision measures. They may
have different conditional rows. The old source S_all is positive.
The transverse source has total spacetime mass L and a fixed positive
terminal-time margin delta_T. The initial recent population is zero,
and

    integral_0^T mass(n_h(t))dt <= L,
    L-integral_0^T mass(n_h(t))dt <=L exp(-delta_T/h).         (DLG2)

Keep ONE positive Gaussian velocity standard deviation R. For the
proof initially also convolve every population and source in position
with Gaussian covariance e I, e>0. Write the resulting densities as
m_e, n_e, S_e and S_all,e, and put `r_e=n_e/m_e`. The cap is
`0<=r_e<=M=1/h`; take 0<h<1. All moment and exhaustion requirements
are supplied by GMS in its original application or DBP1 in the
clock-compatible application.

Define the signed relative logarithmic entropy and mixed production

    D_(h,e)=integral_0^T integral n_e log(r_e),
    P_(h,e)^log
      =R^2 integral_0^T integral
                          m_e (grad_v r_e.grad_x r_e)/r_e.  (DLG3)

Use `0 log 0=0`; derivative expressions are understood by positive
entropy regularization. The entropy negative part is bounded by
`integral m_e/euler`, where euler denotes Euler's number, not the
spatial observation parameter. At every fixed h,e,R it is finite.

## DLG2. Direct logarithmic collision bound with no lower ratio bound

DGC's centered even-kernel Gaussian calculation gives, for either
positive population f,

    c_f >= -C_R f_R,
    integral c_f=0,
    integral (c_f)_+ <=C_R mass(f).                        (DLG4)

These facts survive the common spatial convolution. Write c_n,c_m
for the two smoothed collision densities at one physical time.
Their logarithmic entropy contribution is

    integral (1+log r)c_n -r c_m
      = integral log r c_n -r c_m.                        (DLG5)

For 0<r<=M, split the first integrand according to the sign of c_n
and according to r<1 or r>=1. The only positive parts are bounded by

    (log M) integral(c_n)_+
         +integral_(r<1)(-log r)(c_n)_-
      <= C_R (log M)mass(n)
         +C_R integral n log_-(r)
      <= C_R[(log M)mass(n)+mass(m)/euler].                (DLG6)

Also `-integral r c_m<=C_R mass(n)`. Consequently

    collision production
       <=C_R[(1+log M)mass(n)+mass(m)/euler].              (DLG7)

This proof does not require r to be bounded away from zero. One precise
regularization is

    phi_epsilon(r)=(r+epsilon)log(r+epsilon)-epsilon log epsilon.

Its derivative is `1+log(r+epsilon)` and its old-population coefficient
is `phi_epsilon-r phi_epsilon'=epsilon log(1+r/epsilon)-r`, lying in
[-r,0]. DLG6 applies with `log(M+epsilon)` and the same negative-log
bound. This yields DLG7 on passing to zero epsilon, keeping the
nonpositive terms. If a negative term tends to minus infinity, it only
strengthens the upper inequality. There is no hidden factor M in DLG7.

## DLG3. Fixed-Gaussian transport and the exact discount balance

The actual spatial fluxes after the fixed velocity Gaussian satisfy

    J_e=v m_e+R^2 grad_v m_e,
    K_e=v n_e+R^2 grad_v n_e.

The entropy transport contribution is therefore exactly P^log in
DLG3. The source S_all contributes `-integral r_e S_all,e<=0`.
The recent source and death contribute

    (1/h)integral S_e(1+log r_e)
       -(1/h)integral n_e(1+log r_e).                     (DLG8)

Let `D_T,e=integral n_e(T)log r_e(T)` and
`B_(h,e)^+=integral_0^T integral S_e log_+ r_e`. Integrating the
regularized chain rule and using DLG7 gives

    D_(h,e)
      <=h P_(h,e)^log +B_(h,e)^+
        +L-integral_0^T mass(n_h(t))dt -h D_T,e
        +h C_R[(1+log(1/h))L
                   +(1/euler)integral_0^T mass(mu_t)dt]. (DLG9)

No positive birth constant has been discarded before its cancellation
against the death mass. Since `D_T,e>=-mass(mu_T)/euler` and the whole
mass is at most two, the terminal debit is at most `2h/euler`.
DLG2 pays the source/death mass difference exponentially. Thus all
terms in DLG9 except the current and B^+ tend to zero with h.

At fixed e, the Gaussian scores and the cap justify the transport
integral by the preceding entropy regularization and spatial exhaustion.
For either observed coordinate direction D, the relative Fisher obeys

    integral m |D r|^2/r
      <=2 integral |D n|^2/n+2M integral |D m|^2/m<infinity.

Each ordinary Fisher is bounded by the inverse Gaussian variance times
its population mass. Cauchy--Schwarz makes the absolute mixed integrand
integrable at fixed h,e,R. Thus the regularized denominator r+epsilon
converges to r in the signed current by dominated convergence. All
epsilon terms in the source/death mass cancellation vanish, since
`epsilon log(1+M/epsilon)->0`. DLG7 supplies the required uniform upper
collision bound; no absolute negative-log estimate for positive
collision inflow is claimed or needed.

## DLG4. The positive source logarithm and ordered base limit

At exact base observation and fixed R, DGC3 proves every finite moment
of the source density `a_S=d(G_R*S_tr)/d(G_R*mu)`. The actual transverse
escape gives `N_h(E)<=C h+C exp(-h_0/h)`. Hence for any fixed
`0<theta<1`, Holder's inequality gives

    integral S r^theta <=C_(theta,R) [N_h(E)]^theta.

Using `log_+ r<=r^theta/theta`, for sufficiently small h,

    B_(h,0)^+ <=C_(theta,R) h^theta.                     (DLG10)

Only a fixed positive R is used. The constants need not remain uniform
as R decreases to zero.

For each fixed h,R, common spatial Gaussian observation approaches the
exact base observation. Because r is capped, `r log r` is bounded on
the relevant compact ratio interval and continuous at zero. Conditional
expectation approximation therefore gives

    D_(h,e)->D_(h,0) as e decreases to zero.              (DLG11)

Likewise `B_(h,e)^+ -> B_(h,0)^+`: log_+ is bounded on [0,M], and
convergence in probability under the old observation transfers to the
source by `S<<m`. This is the same ordered source passage as in DGC6.
No estimate of N_h on a simultaneously shrinking neighborhood of E is
inserted.

Set

    P_h^log,*=liminf_(e->0) P_(h,e)^log.

Taking that ordered limit in DLG9 yields the precise gate

    D_(h,0) <=h P_h^log,*
               +C[h^theta+h(1+log(1/h))+exp(-delta_T/h)]. (DLG12)

Constants may depend on the fixed source, R, time horizon, and the
moment reduction. The lower limit may be infinite. The inequality
retains the SIGNED current; no absolute-current estimate has been used.

## DLG5. The singular-source scenario forces logarithmic divergence

The same exact-base argument underlying RSE/DGC gives

    D_(h,0)->+infinity as h decreases to zero.             (DLG13)

For completeness, if a sequence were bounded above, its negative parts
are bounded by the ONE finite old measure m divided by euler. Thus
`integral m r_h log_+r_h` would be uniformly bounded. The elementary
de la Vallee-Poussin criterion makes the densities r_h uniformly
integrable with respect to that same m. A weak L1 subsequence then
exists. The actual narrow convergence `dt n_h -> S_tr`, preserved by
the fixed Gaussian velocity observation, identifies its measure limit
with S. But the bounded exact-base indicator 1_E is an admissible
weak L1 test: DLG4's escape makes its recent integral tend to zero,
whereas S(E)=L>0. This is impossible.

Combining DLG12 and DLG13 gives

    h P_h^log,* -> +infinity.                             (DLG14)

Thus a signed upper bound `P_h^log,*<=C/h` would already contradict the
singular-source scenario. This logarithmic version avoids the need to
choose a power exponent depending on h or to assume uniform constants
in a p->1 limit.

## DLG6. What EWB pays at this gate, and what it does not

Suppose an actual finite BASE channel, followed by endpoint acceptance
as in EWB5/DBP6, is spread through its own Stein intervals. The expected
energy constant uses the base-channel rate, not just the accepted-event
rate. Let nu_birth be its added recent
population and K its additional drift current, so that nu_birth<=n.
The whole birth with endpoint weight one adds no EWB drift current.
In any common positive Gaussian observation, the convex perspective
and conditional Jensen preserve

    integral |K_obs|^2/n_obs
       <=integral |K|^2/nu_birth
       <=C/h                                             (DLG15)

after summing the actual finite channel, where ellipticity compares
the ordinary norm with EWB's matrix inverse norm. The integral here
is over those operational birth intervals and their phase observations;
it is not an unproved physical-time replacement.

In a logarithmic entropy calculation the added recent-population
current pairs with grad log r. Consequently, whenever the accompanying
velocity Fisher term is present with a positive coefficient,

    |integral K_obs.grad_v log r_obs|
       <=epsilon integral n_obs |grad_v log r_obs|^2
                    +(1/(4 epsilon))integral |K_obs|^2/n_obs
       <=epsilon Fisher_v +C_epsilon/h.                 (DLG16)

There is NO factor `h^(-(p-1))` in DLG16. For a p-power test the same
calculation contains `r^(p-1)`, which explains the cap loss recorded
in DBP6. The direct logarithmic gate matches the raw EWB energy scale.

DLG16 is only the payment of the ADDITIONAL ENDPOINT-BIRTH CURRENT.
A valid full argument must still produce the positive Fisher budget,
retain all incoming-history posterior terms, account for the left
incoming source and right transverse receiver, preserve physical death
on d tau, and control WCE's terminal-start spatial trace. None of these
obligations follows merely from DLG15. In particular DLG14 remains an
open signed-current criterion, not a proof of the target.
