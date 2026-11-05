# A quantitative entropy-boundary gap for close opposite initial colors

Date: 2026-10-26. Author: /root.
Status: auxiliary derivation complete; separate audit requested.
This combines the localized full-clock identity with explicit Gaussian
boundary estimates. It does not estimate the retained passive current.

Inputs: NCL at7e42801245a34540bcb5cb80d109c6537602c90c and its audit;
LUC at e0123876ccc4c6439038930739f4d0b5b178e521 and its audit;
SCM's all-dimensional inverse covariance moments and kinetic scaling.
Write sigma=2alpha in(0,2). Use a fixed amplitude interval from LUC and
NORMALIZE its logarithmic average to have mass one.

## EBG1. Initial pair, actual evolution, and statement

Fix a strict core and a smaller starting core as in NCL/LUC, with no
additional early source stop. Use Galilean/kinetic coordinates centered
at the comparison point. Let I be an equiprobable initial label0 or1.
The initial phase on each branch is a deterministic point z_i=(y_i,v_i)
with

    |y_i|<=r^(1+sigma),       |v_i|<=r,       0<r<1.

Both starts have the SAME physical start time. Their actual initial
solution values are close to the opposite labels, and set

    delta=E|f(z_I)-I|+T e,

including the original SCI consistency error in e. Construct the continued
phase and reset color b exactly as NCL/LUC. In particular

    E|b_t-I|<=delta,   E int_0^T Gamma_b dt<=8delta.

Let u(t,h) be LUC's entropy divided by W=log(a1/a0), so0<=u<=1.
There exist structural T_*>0,r_*>0,c>0,C<infinity such that, with
T=T_* and r<=r_*, the complete entropy rectangle boundary has the limit

    B=lim_(h0 down to0){
       int_(h0)^1 [u(T,h)-u(0,h)]dh
       +int_0^T [u(t,h0)-u(t,1)]dt }
       >=c T-C r^sigma-C delta.                         (EBG1.1)

All constants depend only on the admitted core geometry, d,sigma,
ellipticity and the fixed observation amplitudes. They are independent
of the individual solution derivatives and SCI cutoff.

Consequently LUC gives a finite signed limit of its COMPLETE passive
residual over t in[0,T], h in[h0,1], and ALL directional current sizes.
Denoting this limit by P_pass,

    P_pass>=c T-C r^sigma-C sqrt(T delta)-C delta.       (EBG1.2)

For sufficiently small structural r and delta, P_pass>=cT/2>0.
This is a necessary production estimate under a hypothesized close
near-extremal pair, not an upper estimate or contradiction.

## EBG2. Initial information occupies only O(r^sigma) copied horizons

At time0 the hidden state has two deterministic phase atoms and
deterministic colors b_i=f(z_i). Let m0=E b_0. At fixed positive covariance
Sigma=2a C_h, the posterior variance satisfies

    R(P_0,b_0;a C_h)-m0²
        <=C min(1,(z_1-z_0)^T Sigma^(-1)(z_1-z_0)).      (EBG2.1)

One proof randomizes the initial atom label with probability1/2. The
posterior of b is an affine function of the binary posterior, with
slope at most one. Pinsker for the posterior Bernoulli law bounds its
variance by a constant times the mutual information. That information
is at most the mean KL divergence from the two observation Gaussians
to the Gaussian centered at their midpoint, which is a constant times
the displayed quadratic separation. Bounded colors give the bound one.
This proof uses no density of the hidden prior.

SCM gives the single-h scaling

    C_h law=h^(2/sigma) D_h C_1 D_h,
    D_h=diag(h I_d,I_d),

and E||C_1^(-1)||<infinity. Average (EBG2.1) over the independent copy
and fixed amplitudes. Concavity of min(1,x) yields

    u(0,h)-m0²
       <=C min(1, r^(2+2sigma)h^(-2-2/sigma)
                           +r² h^(-2/sigma)).           (EBG2.2)

Split the h integral at r^sigma. Below it use the bound one. Above it,
both powers are integrable at infinity relative to the lower endpoint:
2/sigma>1 because sigma<2. Direct integration therefore gives

    int_0^1 [u(0,h)-m0²]dh<=C r^sigma.                  (EBG2.3)

The two terms each have exactly this order. In particular the bound
does not lose a logarithm at sigma=1 and does not involve a solution
gradient. Constants may diverge as sigma tends to2, which is allowed.

The reset-color budget gives |E b_T-1/2|<=delta and
|m0-1/2|<=delta. Jensen therefore implies

    int_0^1 [u(T,h)-u(0,h)]dh
                                      >=-C delta-C r^sigma. (EBG2.4)

Here u(T,h)>=(E b_T)²; no regularity or overlap of the terminal phase
law is presumed.

## EBG3. A fixed copied horizon blurs a sufficiently short actual evolution

Take copied horizon h=1. The continued phase is an actual kinetic
semimartingale with predictable even stable-comparable velocity kernel,
including after geometric exit. Original stable maximal estimates give,
for a fixed0<eta<1 and starts |v_i|<=eta/4,

    P_i{sup_(0<=t<=T)|V_t|>eta}<=C T eta^(-sigma),       (EBG3.1)

after harmless enlargement of structural constants. This estimate
follows by splitting jumps at a fixed fraction of eta, using large-jump
counting and the small-jump L2 maximal inequality. It is uniform in the
hidden alive flag and the original consistency cutoff.

If also |y_i|<=eta/4 and T<=1, then on this good event
|Y_t|<=eta/4+T eta<=5eta/4. Thus |Z_t|<=C eta for every t<=T.
At fixed copied covariance, Gaussian translation satisfies

    ||G_(2aC_1)(.-z)-G_(2aC_1)||_1
                        <=min(2,C|C_1^(-1/2)z|).

After averaging copy and the actual conditional phase on each branch,
SCM's inverse moment and (EBG3.1) give

    ||Law(O_t|I=i,C_1)-Law(G_(2aC_1)|C_1)||_1
       averaged over copy <=C eta+C T eta^(-sigma).      (EBG3.2)

The copy is independent; no dependence of its covariance on the phase
is hidden in this step. Gaussian mixture densities exist regardless
of singularities of the underlying phase law.

For the hypothetical color I, compare the resulting joint densities
to a common Gaussian with colored density one half of its mass density.
The perspective Lipschitz inequality
|R(p,q)-R(p',q')|<=||p-p'||_1+2||q-q'||_1
bounds its entropy by1/4 plus the right side of (EBG3.2).
Replacing I by b costs at most2E|b-I|<=2delta. Consequently

    u(t,1)<=1/4+C eta+C T eta^(-sigma)+2delta,   0<=t<=T. (EBG3.3)

Choose eta once so that C eta is a small fixed number, then choose
T_*>0 so small that C T_* eta^(-sigma) is also small. Finally choose
r_* so the initial position and velocity hypotheses above hold.
These choices are all structural.

## EBG4. The lower copied edge and the rectangle gap

For the same core and short actual horizon, its geometric exit probability
satisfies P(rho<=T)<=C_exit T, by the original stable maximal bound and
the fixed starting margin. There is no cap-at-T dead flag. The continued
phase after exit is irrelevant to this pre-exit bound.

NCL/LUC proves, with its exact conditional-variance correction,

    u(t,0):=lim_(h down to0)u(t,h)
                >=1/2-2delta-P(rho<=t).                 (EBG4.1)

Make T_* smaller if necessary so that the exit error and both errors in
(EBG3.3) together are at most1/8. Then

    int_0^T [u(t,0)-u(t,1)]dt>=T/8-C T delta.            (EBG4.2)

The lower-edge convergence is bounded, so dominated convergence applies
in t. The first rectangle edge also has a limit by boundedness. Combine
(EBG2.4) and (EBG4.2), absorbing T<=1, to prove (EBG1.1).

## EBG5. What the localized identity now implies

On every h0>0 LUC equates this exact boundary expression to the full
passive residual plus a signed paid error. Its error has total variation
at most C sqrt(T delta)+C delta on h in(0,1), so the error has a finite
limit as h0 decreases. Therefore the complete residual's signed integral
has a finite limit too; no absolute integrability of its separate
microscopic currents is inferred. Subtracting the possible error gives
(EBG1.2).

The fixed-prior Gaussian insertion component of this residual has its
own finite nonnegative amplitude-telescope budget, integrated in actual
time. Subtracting it therefore also gives a finite signed first-variation
limit, but no favorable bound or sign. One must retain the COMBINED
passive first variation and insertion when seeking dissipation.

A structural upper estimate smaller than the lower bound in (EBG1.2)
on these actual near-extremal evolutions would yield a same-time
oscillation exclusion. Frozen-prior estimates cannot supply it: the
PMS/ACT constructions have arbitrarily large signed frozen budgets.
They are not actual bounded-source near-extremal evolutions. Passing
from a same-time oscillation exclusion to the complete Euclidean
interior Holder statement would also require the existing time/scale
bridge, with its hypotheses checked. This note proves only the
boundary-gap and necessary actual-production statements above.
