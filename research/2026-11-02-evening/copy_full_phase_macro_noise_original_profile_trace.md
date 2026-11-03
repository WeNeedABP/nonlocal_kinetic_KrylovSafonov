# Original-profile trace for a full observer with macroscopic velocity noise

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary source-sensitive classification estimate;
independent audit requested. This does not pay SSD3's full vertical
energy by itself and does not assert monotonicity in the shear parameter.

The observation retains its noisy VELOCITY coordinate. This is essential:
the classifier may use the original profile at that observed velocity.
The result is not an improved spatial-only or outgoing-only risk bound.

## MCT1. A fixed velocity-noise profile defines one actual source everywhere

Use the unchanged sharp family and original true martingale
M_t=U_alpha(t,X_t,V_t), with initial binary label I. Let F=clip U_alpha.
The inherited original estimates give

    E|M_T-I|<=C alpha,
    |F(t,x,v)-F(t,y,v)|
                    <=exp(C0 alpha)|x-y|^(alpha/(1+sigma)).

Let (G_x,G_v) be a fixed independent reference vector whose velocity
marginal has probability density q satisfying

    q(w)<=C_q |w|^(-d-sigma),      w!=0,
    E|G_x|^delta<infinity for some fixed delta>0.     (MCT1.1)

The two coordinates may be dependent. The triangular SSD3 macro copy
in MVC1 satisfies these conditions for every 0<delta<sigma. Fix c>0
small enough that

    omega(t,w)=c q(w)/K_t(w)<=1.

For example c<=lambda/C_q suffices. Its actual weighted event clock

    A_t=integral_(0,t] omega(s,w)N(ds,dw)

has jumps at most one and EXACT predictable rate c, at EVERY incoming
velocity, with no incoming-ball restriction:

                    integral omega K_t dw=c.        (MCT1.2)

All physical marks are retained. The weighted source only samples actual
postjump values; it does not replace the original kernel.

For an integer m>=1, cap the accumulated clock using its predictable past
flag, C_t^m=integral 1_(A_(s-)<m)dA_s. Its terminal mass is at most m+1.
SCT and clipping therefore give

    E integral |F(s,X_s,V_s)-I|dC_s^m<=C(m+1)alpha.

Forward compensation at the actual POSTvalue converts this exactly to

    integral_0^T E[1_(A_(t-)<m)
              |F(t,X_t,V_t+G_v)-I|]dt<=C(m+1)alpha. (MCT1.3)

The independent G_v on the right has exactly q as its marginal. No
conditional independence from G_x is needed. Constants absorb the fixed
positive c. The actual clock obeys

    E exp(theta A_T)<=exp[cT(e^theta-1)], theta>0,
    P(A_T>=m)<=exp[-m log(m/(cT))+m-cT], m>=cT.      (MCT1.4)

These are actual-event-clock bounds, not bounds for a reverse compensator.

## MCT2. Classify the spatial coordinate at the OBSERVED velocity

Observe the whole pair

    O_h=(X_t+hG_x, V_t+G_v),       0<h<1.

Put S=log(1/h), theta=min(S,1/alpha), and
epsilon=alpha theta/[16(1+sigma)]. At each fixed (t,v), use the two
closed spatial level sets F(t,x,v)<=epsilon and F(t,x,v)>=1-epsilon.
The original sharp same-time modulus separates them by at least

    rho_epsilon>=c0 exp(-theta/4)>=c0 h^(1/4).      (MCT2.1)

Indeed log(1-2epsilon)>=-4epsilon in the stipulated range; the sharp
prefactor contributes only a fixed positive multiplicative c0. The
nearest-level-set classifier uses v=O_h^v. It is correct whenever

    A_(t-)<m,
    |F(t,X_t,O_h^v)-I|<=epsilon,
    |hG_x|<rho_epsilon/3.

This is a Borel classifier because F is continuous and distances to its
closed level sets can be tested by minima on compact spatial balls.
Empty level sets cause no difficulty on the displayed good event.

The two reference coordinates can be correlated: MCT1.3 pays the marginal
velocity test, and a union bound pays the spatial displacement event by
its unconditional moment. Thus

    P(|hG_x|>=rho_epsilon/3)<=C h^(3delta/4).

Let R_macro(t,h)=E Var(I|O_h). Bayes-risk optimality, MCT1.3 and the
actual cap tail give

    integral_0^T R_macro(t,h)dt
       <=C[(m+1)/theta+P(A_T>=m)+exp(-c1 S)].       (MCT2.2)

There is no receiver radius R, actual velocity tail, spatial output
cutoff, or spatial-moment assumption in this bound. The retained velocity
observation is what permits the universal receiving profile q.

## MCT3. A global almost-inverse-logarithmic rate

For sufficiently large theta choose

    m=ceiling[C2 log theta/log log theta],

with fixed C2 large enough, and enlarge the fixed lower threshold to
ensure m>=cT. Then MCT1.4 is at most theta^(-2). After harmless bounded-
theta adjustments, define

    ell(theta)=log(e+theta)/log log(e^e+theta).

The resulting estimate is

    integral_0^T R_macro(t,h)dt
                  <=C ell(theta)/theta,
    theta=min(log(1/h),1/alpha).                   (MCT3.1)

In the sharp window S<=1/alpha this is
C log S/[S log log S]. At all finer scales it is
C alpha log(1/alpha)/log log(1/alpha), with the same harmless regularized
logarithm convention. No monotonicity of O_h in h has been invoked.

For h_alpha=alpha^p with fixed p>0, the global macro-copy risk tends to
zero at the sharper rate

    C log log(1/alpha)
        /[log(1/alpha) log log log(1/alpha)]          (MCT3.2)

when the iterated logarithms are in their asymptotic range. Formula
MCT3.1 is the nonasymptotic version. This is a source-sensitive full-phase
trace, not a mere consequence of ordinary spatial readability.

## MCT4. Small velocity-noise amplitude concentrates the same source clock

There is a useful uniform variant for stable reference families. Scale
the fixed joint reference vector by b^(1/sigma), 0<b<=b_max, and write
q_b for its velocity marginal. Its stable tail comparison gives

    q_b(w)<=C b |w|^(-d-sigma).

Use the unrescaled actual weight omega_b=q_b/K_t. Its predictable rate
is exactly one and its individual jumps are at most J_b=C b. Hence

    E exp(eta A_T^b)
       <=exp{T[exp(eta J_b)-1]/J_b}.                (MCT4.1)

Fix a cap level m0>T large enough depending only on T. The Chernoff
bound now gives

    P(A_T^b>=m0)
      <=exp{-[m0 log(m0/T)-m0+T]/J_b}
      <=exp(-c2/b).                                (MCT4.2)

The capped terminal mass is at most m0+J_b, uniformly bounded for
b<=b_max. Source compensation and the same classifier for

    O_(h,b)=(X_t+h b^(1/sigma)G_x,
                                      V_t+b^(1/sigma)G_v)

therefore give, uniformly in b,

    integral_0^T E Var(I|O_(h,b))dt
         <=C[1/theta+exp(-c2/b)+exp(-c3 S)].        (MCT4.3)

The reference spatial moment is uniformly bounded because b<=b_max.
In particular, whenever b<=c4/log(e+theta) for a sufficiently small
fixed c4,

    integral_0^T E Var(I|O_(h,b))dt<=C/theta.        (MCT4.4)

This uses the fact that a small-amplitude stable receiver clock has
small jumps while retaining unit predictable rate. It is not a claim
that distinct amplitudes have independent clocks or a joint Carleson
budget. Each displayed amplitude is a genuine test of the same original
profile and law.

## MCT5. Exact relation to the full-phase transfer problem

MVC's rare-microcell calibration satisfies spatial readability and
outgoing risk/debit bounds but does not supply MCT1.3's original-profile
postvalue fidelity. MCT is an additional source-sensitive input for the
full macro observer that MVC leaves open.

The rate ell(S)/S is still not integrable in dS. In particular it cannot
alone bound SSD3's full vertical energy with its critical 1/h coefficient.
Nor does MCT4.4 create a monotone observation chain when the slope or
velocity amplitude changes with h. A compatible positive band debit,
a signed source/transport cancellation, or another genuine physical-law
transfer is still required. No full-phase vertical energy has been
identified with the outgoing projected energy of ASR/LIW.

The theorem improves the actual full-observer trace while preserving its
original profile, cap flags, postjump meaning and true ordinary-time
readout. The unrestricted Holder target remains unresolved.
