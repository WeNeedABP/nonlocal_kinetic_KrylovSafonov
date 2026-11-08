# Exponential center work controls smooth scalar endpoint derivatives

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: CWD. Status: **WRITTEN AUXILIARY CRITERION AND PROPER-CLASS LOCALIZATION; independent audit requested.**

The exact target remains unresolved. The result uses genuine smooth global proximal minimizers at every finite field, not a smoothing or convexification of a discontinuous minimizing graph. It permits their center derivatives to diverge along the native sequence. Passing actual center shocks remains a separate obligation.

## 1. Deterministic derivative estimate in the exact variables

At each finite index n, let h_n>=0 be a smooth scalar profile and let

    g_n(t,x,c)=argmin_v [h_n(t,x,v)+b(v-c)^2]

be a UNIQUE smooth global minimizer on the common source-center region considered. Its center derivative is nonnegative. Fix a center history eta and the actual family

    (X_n^z)'=g_n(t,X_n^z,z+eta(t)),    X_n^z(0)=x_n,
    z in I=[-R,R].                                      (CWD1)

The initial position does not depend on z. All members use a COMMON stopping time tau_n, the same number for every z at a fixed residual outcome. The stop may depend on the paths at finitely many fixed outer offsets and the common Brownian past, but not on an independently sampled interior offset. All paths are frozen together after that stop. Before it they use genuine global minimizers of the original profile.

Assume the one-sided relative derivative bound

    (g_n)_x <= kappa (g_n)_c,      kappa>=0,             (CWD2)

on the actual region, with kappa independent of n. There is no uniform upper bound on (g_n)_c. With q_n=partial_z X_n^z and

    J_n(t,z)=int_0^(t wedge tau_n) (g_n)_c(s,X_n^z,C_s^z)ds,

the ordinary differential equation gives, before the common stop,

    q_n'=(g_n)_x q_n+(g_n)_c,       q_n(0)=0.

Variation of constants gives q_n>=0. For kappa>0,

    (1+kappa q_n)' <= kappa (g_n)_c(1+kappa q_n),
    0<=q_n(t,z)<=[exp(kappa J_n(t,z))-1]/kappa.         (CWD3)

For kappa=0 the upper bound is J_n. A convenient bound valid in both cases is

    sup_(t<=T) q_n(t,z) <= J_n(T,z) exp(kappa J_n(T,z)). (CWD4)

The common stop is essential. Since tau_n is fixed as z varies, differentiating the stopped family does not introduce a derivative of an offset-dependent exit time. Independently frozen paths after distinct exits would not satisfy this argument or necessarily preserve order.

For the affine or cutoff-affine profiles in PAV,

    h=A(t,x)+Phi(t,v)-a(t,x)v

on the winning velocity region, the stationarity equation gives

    g_x=(a_x/(2b))g_c.

Thus an upper bound a_x<=K yields (CWD2) with kappa=max(K,0)/(2b). More generally, on a smooth true winning branch,

    g_x/g_c=-h_xv/(2b),                                (CWD5)

so CWD2 is a one-sided mixed-derivative premise. The exact target does not presently supply that premise.

## 2. Why the needed exponential quantity is actual center work

Take eta=sqrt(2)B. Write D=inf_v[h+b(v-c)^2] and

    Psi=(bc^2-D)/(2b).

At a smooth unique winner,

    Psi_c=g,       Psi_cc=g_c>=0.

The NBG Gaussian Bregman gap is

    R_j=Psi(t^+,x^+,c+xi_j)-Psi(t^+,x^+,c)-g(t^+,x^+,c)xi_j,
    xi_j~N(0,2h_j),                                    (CWD6)

where the true postflight winner is chosen before the fresh increment. At a fixed classical field and localization, the quadratic-variation limit gives

    sum_(alive j) R_j -> int_0^tau g_c(t,X_t,C_t)dt=J,   (CWD7)

in probability as the actual mesh is refined. To verify the factor, the Taylor leading term is g_c xi_j^2/2; its compensator is g_c h_j. Smoothness on that fixed compact makes the remainder negligible. The last exit-causing increment is included and its overshoot tends to zero in this fixed-field limit. No rough-limit Hessian/path product is identified.

The positive-envelope version of the NEL calculation consequently controls 2bJ. Here are the exact assumptions and the needed part of that calculation. Suppose the same actual stopped family has:

- h>=0 on its full receiving fibers;
- an upper original source bound (T+L_k)h<=S_* on the fixed source region, with the same essential-source passage used in NSE;
- initial D<=D_* uniformly over I;
- the full stable row bounds and original receiving values;
- the same mesh-before-field-limit order, predictable alive convention and final full Gaussian increment as NSE/NBG.

At a global minimum, negative receiving second differences obey

    delta_w^2 h >= -2 min(b|w|^2,D).

Their full stable integral is at most C b^(sigma/2)D^q, q=1-sigma/2. The old-winner flight estimate therefore has positive drift at most

    S_*+C b^(sigma/2)D^q.

Accumulate the nonnegative center work, W_j=2b sum_(k<j)R_k, and put Y_j=D_j+W_j. Discarding any other favorable receiving or flight work does not weaken the argument. At the fixed field choose the mesh so its normalized Taylor remainder is at most h_j. With any gamma>0, Young's inequality gives

    0<=Y_j^+ <= (1+gamma h_j)Y_j+a_0 h_j,
    a_0=S_*+1+C b gamma^(-q/(1-q)).                    (CWD8)

At the center update the exact identity is

    Y_(j+1)=Y_j^+-2b(u_j-C_j)xi_j+b xi_j^2,
    b|u_j-C_j|^2<=Y_j^+.                              (CWD9)

The conditional Gaussian Laplace calculation is therefore precisely NEL8. Choosing

    gamma=1/T,      eta_0=1/(8bT),
    eta_T=exp(-3/2)/(8bT),                             (CWD10)

gives a uniform bound

    E exp(theta max_j Y_j)<=C_theta
    for every 0<theta<eta_T.                          (CWD11)

The finite constant depends on the displayed initial/source/localization data, b,T,sigma and ellipticity, but not on the refining mesh or field index. This is the same elementary exponential-supermartingale proof as NEL9--14. It uses nonnegativity of D and the full Gaussian increment, not a Markov or independence assertion for the feedback field.

First take the fixed-field mesh limit and use (CWD7), with a strictly smaller exponent if needed. Lower semicontinuity then yields

    E exp(theta 2b J_n(T,Z))<=C_theta                 (CWD12)

for the SAME actual independently sampled uniform offset Z and the same common stop. This is a direct positive-profile application; it does not transfer a budget from a different color law or from a smoothed graph.

Exact inherited sources: NBG, `../../2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md`, blob `4e800bf771666424f65c879bafbe8883890a53a2`; NEL, `../../2026-11-05-native-overlap/notes/receiving_geometry_native_exponential_positive_ledger.md`, blob `2990772868628cd36ecafeaba00b213c478fd78c`; NSE, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`, blob `15ac751466206b6d6582058b09d1e3eaa28de537`. The new derivative argument does not rely on a claim that NEL alone supplies endpoint regularity.

## 3. Uniform integrability of the actual fan derivative

Assume the strict compatibility condition

    kappa < 2b eta_T=exp(-3/2)/(4T).                   (CWD13)

Choose theta<eta_T and p>1 such that

    p kappa < 2b theta.                               (CWD14)

The remaining exponential margin absorbs the polynomial factor J_n^p in (CWD4). Since Z is uniform on I, (CWD12) implies

    E int_I sup_(t<=T)|partial_z X_n^z(t)|^p dz <= C.   (CWD15)

The same conclusion is immediate from an independently established actual-work estimate (CWD12) at any rate satisfying (CWD14); the concrete NEL rate is just one sufficient choice. No claim uniform in arbitrary T,b or source bounds is made.

For affine tilts with a_x<=K, a sufficient explicit condition is

    K < b exp(-3/2)/(2T).                              (CWD16)

This is a numerical compatibility condition on the chosen actual source region and horizon. One cannot enlarge b or shorten T and then silently reuse a range event or source-region constant whose parameters have changed.

Under the common bounded source-center/height localization, the stopped velocities are uniformly bounded. Equation (CWD15), the one-dimensional Sobolev inequality in z and that time-Lipschitz bound make the stopped families tight as continuous functions of (t,z). In any jointly retained limit, the distributional parameter derivative has an L^p density for almost every time and residual outcome. One direct justification is to use lower semicontinuity of the W^(1,p)(I) norm under uniform convergence, first integrated in t and then in the probability law. The uniform bound (CWD15) gives the needed finite expectation. Equivalently, retain weak L^p derivative fields jointly with the endpoint families and identify their distributional derivatives against smooth parameter tests.

Consequently the limiting actual endpoint maps are absolutely continuous and have zero singular Stieltjes image defect. This conclusion is stronger than the conditional SDO defect threshold, but is obtained only under the explicit relative-derivative, common-stop and exponential-rate assumptions above.

## 4. A common-stop construction for the affine-tilt proper class

Here is a concrete way to verify the common-family height localization without an invalid union bound over all offsets. This section assumes the full affine shape of PAV; its cutoff variant works when all relevant winners and fixed receivers remain in the affine patch.

Choose the receiver triple centered at v_*=0. PAV's polynomial argument gives, in addition to the a_x estimate,

    |A_t|<=F_* .                                      (CWD17)

Assume h>=0 on every receiving fiber and that Phi and Phi_v have uniform bounds on each of the FIXED velocity compacts used below. These are explicit proper-class assumptions, not consequences of the generic native ledger.

Use the two outer actual paths z=-R,+R and stop all offsets together when either outer envelope height reaches H, the common Brownian center exits its prescribed bounded region, or an outer source path exits a fixed spatial interval J. Include the true last increment at the discrete stage, then take its fixed-field limit. Before this common stop, the outer winners satisfy

    |v-C|<=sqrt(H/b).

They thus lie in a fixed compact. Stationarity gives

    a=Phi_v(t,v)+2b(v-C),

so a is uniformly bounded at every visited outer state. From

    A=h(t,x,v)-Phi(t,v)+a v

and h(t,x,v)<=D<=H, A is uniformly bounded above at those visited states.

The two outer position paths are continuous and begin at the SAME x_n. Every point between the minimum and maximum positions visited by them up to a time t was visited by at least one outer path at some time s<=t. Equation (CWD17) then bounds A(t,x) at every such point by the outer-state bound plus F_*T. Scalar ordering puts every intermediate path X^z(t), z in [-R,R], in that visited spatial interval.

At an intermediate state, testing the proximal objective with v=0 gives

    D(t,X^z,C^z)<=A(t,X^z)+Phi(t,0)+b|C^z|^2<=H',      (CWD18)

where H' is a fixed constant. Thus ALL intermediate paths remain in a common finite-height source-center region before the two-boundary stop. Their selected velocities are uniformly bounded by nonnegativity and the quadratic penalty. No probability estimate for the maximum over an uncountable parameter family was used.

The source interval J is chosen with margins so every point between the outer positions remains in it. The common stop depends only on the two fixed boundary paths and the revealed Brownian history, hence is admissible in the sampled interior path's enlarged past filtration. Since it is independent of the sampled Z and constant as the parameter argument z varies, it is also admissible in the derivative calculation in Section 1.

If the same actual outer paths have a positive-probability simultaneous range event before this common stop, CWD15 gives absolute continuity of the corresponding retained endpoint maps on that event. The actual-law identification and receiving budgets then permit the usual SOF/SDO common-occupation implication. The existence and probability of that range event remain hypotheses unless separately supplied by the exact SOF construction with these same parameter choices.

## 5. The unclosed native steps

This result identifies a genuine way in which exponential center work can pay endpoint derivatives: the missing spatial expansion must first be dominated by the SAME center derivative with a compatible coefficient. NEL by itself does not supply CWD2, the common-family localization, or a range event.

For the PAV affine-tilt class, the original source supplies CWD2, and CWD17--18 provide a common height localization under the additional uniform velocity-potential bounds. This relaxes the earlier uniform lower bound on proximal curvature: the finite-field minimizers need only be genuine, smooth and unique; their center derivatives can diverge, provided the actual center-work estimate is retained.

If a finite field already has a discontinuous proximal graph with multiple global minimizers, the ordinary parameter derivative equation in CWD3 has not been justified. One must retain the spatially weighted local-time trace of actual center shocks, with its exact source and limiting conventions, or establish a measure-valued version of the argument. Replacing the true graph by a mollified or convexified velocity field and assigning it the native budget would be invalid. This remains the substantive next extension.
