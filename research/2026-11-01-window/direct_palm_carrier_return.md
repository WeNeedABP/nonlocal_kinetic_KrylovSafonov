# Natural-scale Palm cohorts return to every fixed carrier in mean

Date: 2026-11-01. Author: `/root/direct_route`.
Status: new auxiliary proof; independent audit requested. This proves an
actual normalized return-mass statement left open by the event inequalities
OCK alone. It gives no rate for changing Borel observables or for thresholds
that decrease with the mark scale, and does not resolve the Holder target.

## PCR1. Same-law setting and statement

Use exactly the actual conservative law, finite horizon T, interior carrier
E, finite B, shells r_j and j-triggers from CPK1--CPK4. Write

    rho(dt,dx,dv)=dt Law(X_t,V_t),
    h_j=a r_j^sigma <=eta,
    K_j=E N_j,

where a>0 is fixed and N_j is the total j-trigger count. The original law
and the Borel carrier remain FIXED as j tends to infinity. In particular

    c M_B <= r_j^sigma K_j <= C M_B,

and M_B>0. Define the probability on a trigger followed by a uniformly
sampled later age through

    E_Palm,j F
      = (1/(h_j K_j)) E sum_(tau a j-trigger)
                                integral_0^(h_j) F(path,tau,u)du.

For every bounded Borel function g on physical spacetime-phase,

    E_Palm,j |g(tau+u,X_(tau+u),V_(tau+u))
                         -g(tau,X_tau,V_(tau-))| ->0.       (PCR1)

Consequently, for the fixed bounded-velocity carrier

    S={(t,x,v):(t,x) in E, |v|<=B,
                              n(t,x).v=c(t,x)},

one has

    Pi_j[(1/h_j) integral_tau^(tau+h_j)
                           1_S(t,X_t,V_t)dt] ->1.           (PCR2)

In particular the same conclusion holds with only `1_E(t,X_t)`, or
with `1_E(t,X_t)1_{|V_t|<=B}`. Combining PCR2 with OCK6 shows that
CPK's postjump roughness is supported on almost the ENTIRE short window
in mean, except for the low-noise failure contribution and the vanishing
mean carrier deficit. This still concerns a threshold r_j/8 tending to zero.

More precisely, for R_(tau,j) from OCK4,

    liminf_j Pi_j(R_(tau,j)/h_j) >=1-C_0 a.                 (PCR2a)

Indeed R/h equals the bounded carrier return fraction on G, lies in [0,1]
everywhere, and `Pi_j(G^c)<=C_0 a`; apply PCR2 and subtract that failure
probability. This is a mean occupied-fraction lower bound, not just the
positive-clock event statement OCK8.

## PCR2. Endpoint and incoming marginals are uniformly integrable against rho

Let C_j(t)=N_j((t-h_j)^+,t] be the number of recent j-triggers. Define
finite incoming and endpoint measures on spacetime-phase by

    beta_j(phi)=r_j^sigma E sum_tau phi(tau,X_tau,V_(tau-)),
    nu_j(phi)=(1/a) E integral_0^T
                                   C_j(t)phi(t,X_t,V_t)dt.

Each trigger lies at least eta from both physical endpoints, so its whole
following h_j interval is retained. Fubini gives

    nu_j(phi)=r_j^sigma E sum_tau
                   (1/h_j)integral_0^(h_j) phi(tau+u,Z_(tau+u))du,
    mass(nu_j)=mass(beta_j)=r_j^sigma K_j.                    (PCR3)

The trigger intensity lambda_j(t) is predictable and bounded above by
`C r_j^(-sigma)`. Compensation and V=V_- dt-almost everywhere give

    beta_j << rho,       0<=d beta_j/d rho<=C.                (PCR4)

For every fixed p>1, the bounded intensity on the deterministic interval
`((t-h_j)^+,t]` gives

    E C_j(t)^p <= C_(p,a),                                  (PCR5)

uniformly in t and j. One elementary proof applies the counting exponential
martingale: for theta>0, conditional on the interval's left endpoint,

    E exp(theta C_j(t))
            <=exp(C a (exp(theta)-1)).

The count has bounded intensity on each such interval; localization and
monotone convergence justify the usual exponential supermartingale formula.
It does not require a Poisson count, deterministic rate, or independence
from the carrier.

Disintegration of `dt dP` over `(t,X_t,V_t)` and Jensen therefore give

    nu_j << rho,
    integral |d nu_j/d rho|^p d rho
                  <=a^(-p) integral_0^T E C_j(t)^p dt
                  <=C_(p,a,T).                            (PCR6)

Thus BOTH marginals of the scaled trigger/endpoint coupling are uniformly
integrable with respect to the SAME finite phase occupation measure rho.
No Lebesgue phase density is used. The constants may deteriorate as a
decreases to zero, which is why a remains fixed in PCR1--PCR2.

## PCR3. The trigger/endpoint coupling concentrates on the diagonal

At a trigger, `|V_(tau-)|<=B` and `|Delta V_tau|<=2r_j`. For every fixed
epsilon>0 and all sufficiently large j, the actual conditional stable
maximal estimate gives

    P(sup_(0<=u<=h_j)|V_(tau+u)-V_tau|>epsilon | F_tau)
                                  <=C h_j epsilon^(-sigma). (PCR7)

On the complementary event, every u<=h_j satisfies

    |V_(tau+u)-V_(tau-)|<=2r_j+epsilon,
    |X_(tau+u)-X_tau|<=h_j(B+2r_j+epsilon).

After summing over the finite j-trigger stopping times and conditioning
at each trigger, PCR7 also holds in the normalized trigger Palm average.
For every bounded uniformly continuous g,

    E_Palm,j |g(tau+u,Z_(tau+u))-g(tau,X_tau,V_(tau-))|
      <=omega_g(h_j(1+B+2r_j+epsilon)+2r_j+epsilon)
                             +2||g||inf C h_j epsilon^(-sigma).

First let j tend to infinity with epsilon fixed, then let epsilon tend
to zero. This proves PCR1 for every g in C_c, and proves diagonal
concentration of the coupling. No derivative of the Borel field is used.

## PCR4. Fixed Borel observables inherit this continuity

Let g be bounded Borel and choose g_m in C_c converging to g in L^q(rho),
where q=p/(p-1). The finite Borel measure rho on Euclidean space is Radon,
so this density statement follows by regular approximation of indicators
and then bounded simple functions. The approximants may be clipped to the
same uniform bound as g.

Use the two marginals from PCR2 to bound the approximation error in the
scaled coupling by

    integral |g-g_m|d beta_j + integral |g-g_m|d nu_j
      <=C ||g-g_m||_(L^1(rho))
                         +C_(p,a,T)||g-g_m||_(L^q(rho)).     (PCR8)

The normalizing mass `r_j^sigma K_j` has the fixed positive lower bound
`c M_B`. Hence the same bound, divided by c M_B, holds in E_Palm,j and
is uniform in j. First take j to infinity for a fixed smooth g_m using
PCR3, then take m to infinity. This proves PCR1.

The incoming trigger belongs to S almost surely by CPK's compensated
incoming trace. Apply PCR1 with the fixed Borel indicator g=1_S. The
incoming value is one, so its mean difference is exactly the mean
fraction of the following interval spent outside S. This proves PCR2.

## PCR5. What is and is not improved

OCK's event identities alone did not imply a normalized return-mass bound.
PCR supplies that bound by an ADDITIONAL actual-law argument: recent trigger
counts have uniform moments on the natural time scale, their endpoint
cohorts are dominated in Lp by the one fixed occupation rho, and their
incoming/endpoint coupling concentrates on the diagonal.

It follows in particular that, for every fixed epsilon>0,

    Pi_j((1/h_j)integral_tau^(tau+h_j)1_S dt <1-epsilon) ->0.

This does not control `d_B(z_tau,z_(tau+u))/r_j`. For any fixed bounded
Borel truncation of n,c, PCR1 controls its UNNORMALIZED mean change, which
can tend to zero much more slowly than r_j. The CPK lower bound requires
changes of size only r_j/8. Thus PCR and CPK are compatible: the process
returns almost immediately in occupation while the carrier plane changes
by a small but scale-significant amount.

An upper modulus at precisely that moving threshold, or a summable
scale-weighted cost for these changes, remains unpaid. Uniform integrability
in PCR6 has constants depending on a and applies to a FIXED law and FIXED
Borel test. It cannot be silently upgraded to a family-uniform rate or to
test functions selected separately at each j.

The complete exact target remains the one in `../../launch_message.txt`.
No full-PDE regularity or counterexample is asserted.

## PCR6. A diagonal sequence returns in a vanishing fraction of noise time

The fixed-a statement permits the following qualitative diagonal corollary.
There is a deterministic sequence a_j decreasing to zero, as slowly as
needed for this one law and carrier, such that

    h_j=a_j r_j^sigma,
    Pi_j[(1/h_j) integral_tau^(tau+h_j)1_S dt] ->1,
    Pi_j[(1/h_j) integral_tau^(tau+h_j)
          1_E(t,X_t)1_{|V_t|<=B}
          1_{d_B(z_tau,z_t)>r_j/8}dt] ->1.             (PCR9)

The sequence can additionally be chosen with `sum_j a_j=infinity`.

To prove this, fix a sequence of positive admissible constants a^(m)
decreasing to zero. For each m, PCR2 supplies an index J_m beyond which
the mean carrier deficit at that fixed a^(m) is at most 1/m. Choose the
indices strictly increasing; when choosing J_(m+1), also make
`(J_(m+1)-J_m)a^(m)>=1`. Put a_j=a^(m) on the mth block. Then the
carrier deficit tends to zero, the series of a_j diverges, and the
low-noise failure bound is C_0 a_j tending to zero. On the low-noise
event OCK6 identifies return occupation with rough-plane occupation,
which proves the second limit in PCR9.

The moment bounds in PCR6 are NOT asserted uniform as a_j decreases:
the argument applies the proved fixed-a limit separately on each block.
The selected sequence depends on the actual law and carrier and supplies
no structural rate. Thus even this very fast return conclusion does not
give a contradiction to an arbitrary Borel plane field. It says that a
positive such carrier must reencode the transverse mark into its plane
in much less than the natural velocity-noise time, while the velocity
itself stays near the postjump value with probability tending to one.
