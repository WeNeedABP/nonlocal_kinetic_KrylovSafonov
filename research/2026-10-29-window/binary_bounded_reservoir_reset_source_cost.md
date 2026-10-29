# Bounded latent-velocity resets force a logarithmic outward source cost

Date: 2026-10-29. Author: /root/binary_current.
Status: proved conditional actual-law estimate; independent audit requested.
This is a quantitative obstruction to a proposed source-preserving control,
not a counterexample to the target and not a solution of its unrestricted
coefficient current. The comparison law below is explicitly a NEW law.

Frozen sources read in full:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25.
- SMT, ../2026-10-28-window/entropy_approximation_sharp_martingale_thinning.md,
  cbf650921983414ad3e42c9a703d458b339f5169.
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06.
- FRF, ../../fast_reset_actual_random_flight_coupling_20261027a.md,
  be63cb4b8a286e970baca549ede5a65fe063c7d6.
- FMCa, ../../fast_reset_martingale_cancellation_20261027a.md,
  71f57304c2bd5378126456a6d89845b277d12535.

## BRS1. The sharp field and a controlled law

Use MRP's exact deterministic field U_alpha, initial binary I, and its
two-anchor initial law. Write F_alpha=clip_[0,1]U_alpha and

    Y_t=I+(1-2I)U_alpha(t,Z_t).

The reflection of physical time can be incorporated into the definition of
U_alpha as in MRP. The initial law has E|Y_0|<=C alpha, both tag masses are
at least p_*>0, |X_0|<=B_0, and E|V_0|^beta_0<=C for some beta_0>0.
Reduce beta_0 below min(1,sigma) if necessary. The same sharp field has

    dist(U_alpha(t,z),[0,1])
       <=C_T alpha[1+log(2+|z|)](2+|z|)^alpha,             (BRS1.1)
    |F_alpha(t,x,v)-F_alpha(t,y,v)|
       <=exp(C_T alpha)|x-y|^(alpha/(1+sigma)).           (BRS1.2)

Fix 0<t_0<T. A controlled law Q is required to retain the initial tagged
law and to have X'=V, an EVEN stable jump component with multiplier in
[lambda_0,Lambda_0], and an additional finite reset component. The stable
component has zero symmetric-truncation drift and no continuous velocity
martingale. All controls may depend on the retained initial tag, the
additional variables introduced below, and the entire past.

Assume under Q that the same field has the true semimartingale identity

    Y=Y_0+N+B,        A_T^+=TV^+(B;[0,T]),               (BRS1.3)

where N is a true martingale and B is continuous, predictable, integrable
finite variation. At each fixed finite control rate this is the identity
obtained from the original exact martingale by the usual finite-channel
change of compensator, with localization removed using MRP's growth bound.
No original occupation estimate is silently transferred to Q.

If R is an even channel removed from the original kernel and J is an added
finite receiving channel, then explicitly

    dB_t=(1-2I)(L_J-L_R)U_alpha(t,Z_(t-))dt.              (BRS1.4)

For a non-even finite J, L_J uses the RAW increment U(v+w)-U(v); no even
pairing or missing compensation drift is inserted. The remaining stable
component must still have the fixed lower bound lambda_0.

## BRS2. The exact inward-addition extension of SMT

Suppose Q has a uniform maximal phase beta_0 moment, independent of its
finite addition/removal rates. Then, for sufficiently small alpha, BRS1.1
gives

    E_Q sup_(t<=T) dist(Y_t,[0,1])<=C alpha,
    E_Q sup_(t<=T) dist(Y_t,[0,1])^2<=C alpha^2.         (BRS2.1)

The spare beta_0 moment pays both the logarithm and the 2alpha power.
If B=-A is nonincreasing, exactly the SMT2 expectation and SMT3 Tanaka
argument yields

    E_Q A_T<=C alpha,
    sup_t E_Q |F_alpha(t,Z_t)-I|<=C alpha,
    E_Q TV(B^F;[0,T])<=C alpha.                        (BRS2.2)

The full clipped martingale bracket, including both stable and reset
jumps and any continuous clipped martingale part, is O(alpha) by Ito's
formula for |F-I|(1-|F-I|). Thus arbitrary finite INWARD additions have
the same rate-independent source conclusion as outward removals, provided
their NEW-law moments are uniform. A sufficient addition sign is

    (1-2I)[U_alpha(t,x,u)-U_alpha(t,x,v)]<=0

for J-almost every receiving velocity u. The weaker aggregate condition
(1-2I)L_J U_alpha<=0 is also sufficient, and may be combined with an
outward removal. This proves a conditional sign lemma, not existence of a
prescribed receiving law satisfying its sign.

## BRS3. A positive-drift version of the original receiver estimate

Under the same maximal moment bound put D=E_Q A_T^+. For any stopping time
tau, optional sampling of BRS1.3 at tau wedge T gives

    E_Q[1_(tau<=T)Y_tau]
       <=E Y_0+D+E_Q Y_T^-<=C alpha+D.

Because |F_alpha-I|=clip_[0,1]Y and its difference from Y is bounded by
dist(Y,[0,1]), BRS2.1 then implies

    E_Q[1_(tau<=T)|F_alpha(tau,Z_tau)-I|]<=C alpha+D.   (BRS3.1)

This uses no martingale identity for the clipped field and no sign of B.

Inside the retained stable component mark OLU's FIXED finite even channel
J_0(w)=j_0(1+|w|)^(-d-sigma), with j_0 small enough for lambda_0. Record
only its first n events, and do not stop or alter the process. Apply
BRS3.1 separately to these n stopping times, then compensate:

    E_Q int_0^T 1_(N_(t-)<n) int J_0(w)
         |F_alpha(t,X_t,V_t+w)-I|dw dt
                                      <=C n(alpha+D). (BRS3.2)

The marked count has a deterministic fixed rate q_0=int J_0, even though
the other control reads its past. Its usual exponential count bound is
therefore uniform in all additional reset rates.

Set m_alpha(t,x)=average_(a in B_1) F_alpha(t,x,a). The same receiving
lower bound and nearest-level-set classifier as OLU2 give, for s large and
alpha s<=c_0, and every R>=1 and integer n>=1,

    Risk_Q(exp(-s))
       <= C(1+R)^(d+sigma)n(alpha+D)/(alpha s)
          +C R^(-beta_0)+P_Q(N_T>=n)+C exp(-3s/4).     (BRS3.3)

Here Risk_Q(r)=E_Q Var(I | H,X_H+rG_obs), H is independent uniform on
[t_0,T], and G_obs is an independent standard Gaussian. Restricting the
receiver integral to this time interval changes only its fixed constant.
The classifier sees H and the noisy POSITION; it does not see any added
reservoir variable, the velocity, or the count. Its clean error threshold
is epsilon=alpha s/[16(1+sigma)]. BRS1.2 separates the two clean level sets
by at least exp(-C-s/4). This proves the displayed noise error and avoids
replacing the sharp prefactor by an uncontrolled constant.

For D=0, optimizing n and R recovers OLU's rate, now for this supermartingale
controlled law. For the lower bound below it is better to keep n and R
FIXED after a positive overlap constant is known.

## BRS4. Bounded latent targets preserve moments and yield real overlap

Sample one vector G independently of the initial tagged variables, uniform
on a fixed ball B_L, where L>(B_0+1)/t_0. It is a retained initial auxiliary
variable, available to the control. Prescribe genuine reset rate q>=1 and
receiving velocities

    G+q^(-2)xi,

where each xi is a fresh independent variable with a fixed smooth density
supported on B_1. The reset compensator is the corresponding deterministic
receiving density conditional on G. Thus the reset clock is Poisson and
independent of the initial tagged variables and G. The stable component
may nevertheless depend on the full past of this clock and on G.

This is different from independently centered bounded velocities at every
reset: it preserves a RANDOM bounded velocity for the duration of a path.
It is also different from FRF's receiving covariance q; no growing velocity
moment is needed here.

Let M^v be the stable velocity component with all reset jumps subtracted.
The stable upper bound gives E_Q sup|M^v|^beta_0<=C_T uniformly in q.
Between resets V changes by M^v, and every receiving velocity is bounded
by L+1. Hence, pathwise,

    sup_(t<=T)|V_t|<=|V_0|+L+1+2 sup_(t<=T)|M^v_t|,
    sup_(t<=T)|X_t|<=B_0+T sup_(t<=T)|V_t|.            (BRS4.1)

These are the uniform NEW-law moments required in BRS2--3. This deduction
does not use any estimate on the field's drift B.

On the same space define the free flight with the same initial state,
clock, G and receiving xi, but without the stable component. FRF3--4 and
FMCa1--4 apply to its difference from the actual motion: the difference
proofs allow arbitrary common receiving velocities. Therefore for every
fixed 0<kappa<1,

    ||Law_Q(I,H,X_H+q^(-kappa)G_obs)
       -Law_Q(I,H,Xbar_H+q^(-kappa)G_obs)||_TV ->0.     (BRS4.2)

For sigma<=1 use FRF's beta moment with
beta(1+1/sigma)-1>kappa beta; such beta<sigma exists. For sigma>1 use
FMCa's p moment and 1+1/sigma-1/p>kappa with p<sigma. Neither difference
estimate asks for an initial p moment.

If ell_0 is the first waiting time capped at t, the free flight satisfies

    |Xbar_t-(X_0+tG)|<=|V_0-G|ell_0+T q^(-2).          (BRS4.3)

Use the beta_0 moment, the exponential clock independent of initial data,
and Gaussian translation in total variation. For r=q^(-kappa), the right
side of the corresponding smoothed-law error is bounded by

    C(qr)^(-beta_0)+C q^(-2)/r ->0.                   (BRS4.4)

The bounded latent target is independent of I and X_0. At every
t in [t_0,T], both tagged densities of X_0+tG are bounded below on B_1
by a fixed positive constant, because |X_0|<=B_0 and tL>B_0+1. Their
Gaussian-smoothed versions have a uniform positive lower bound on a
smaller fixed ball for 0<r<=1. The two nontrivial tag masses are retained.
The binary-risk integrand ab/(a+b) is Lipschitz in the two finite densities,
so BRS4.2--4.4 imply

    Risk_Q(q^(-kappa))>=c_*>0                          (BRS4.5)

for all sufficiently large q, uniformly over every permitted stable
control. This is a proved noisy overlap on the NEW reset law; it does not
claim unsmoothed overlap or transfer a fixed measurable label through q.

## BRS5. Necessary positive drift: alpha log q

Apply BRS3.3 with s=kappa log q. Choose R and then n, independently of
alpha and q, so that the velocity and fixed-channel count tails together
are at most c_*/4. Enlarge the fixed lower bound on q so that the final
Gaussian-classifier tail is at most c_*/4. Comparing with BRS4.5 forces

    D=E_Q TV^+(B;[0,T])
                   >=c alpha log q-C alpha,          (BRS5.1)

whenever q>=q_* and alpha log q<=c_1. All constants are structural for
the displayed fixed horizons, anchor bounds, lambda_0,Lambda_0 and L.

For q=alpha^(-a), a>0 fixed, this exceeds an O(alpha) budget by a
logarithmic factor. At q=exp(c/alpha) with fixed sufficiently small c>0,
it gives a fixed positive source cost. The latter rates are finite at
each alpha; no uniform likelihood estimate is being used.

In the explicit finite-channel setting BRS1.4, the necessary cost is

    E_Q int_0^T [(1-2I)(L_J-L_R)U_alpha]_+(t,Z_t)dt
                             >=c alpha log q-C alpha. (BRS5.2)

This is the positive part of the NET drift. It permits arbitrary signed
cancellation between resets and even removals before taking that part.
Consequently an inward-addition/outward-removal construction with B<=0
cannot retain these prescribed full reset compensators, a fixed stable
lower bound, and the same sharp field for such a family. It must lose at
least one of those premises. Selecting only inward reset proposals changes
the receiving clock/law and does not satisfy BRS4's overlap hypotheses.

## BRS6. What this does and does not resolve

The addition extension in BRS2 is valid, but its sign is not compatible
with an arbitrary desired receiver. BRS5 gives an actual quantitative
test of this mismatch while avoiding FRF's growing velocity moment.
It pays neither the original-law coefficient-revelation current nor a
transfer of its sources through a new law.

In particular the SMT residual multiplier left after outward curvature
removal need not make the paired posterior current nonpositive. For a low
tag it may remain on negative paired curvature, which has the potentially
POSITIVE coefficient-revelation sign when the posterior curvature agrees.
No sign alignment between a rough latent U curvature and a copied posterior
curvature has been assumed in the proof above.

The next positive obligation is still to bound the original mixed current
or to find a comparison whose own net source is paid. The estimate here
rules out a natural proposed source shortcut; it does not turn that missing
comparison into a theorem.
