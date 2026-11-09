# Exact center rectification for affine tilts, with the energy gate retained

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: ACR. Status: **WRITTEN CONDITIONAL ACTUAL-LAW INTERFACE; independent audit requested.**

This note does not infer control energy from the original source. AFC already supplies a stronger direct finite-height conclusion under its full affine curvature assumptions. ACR records a different interface that permits nonconvex proximal graphs and makes its separate energy and receiver premises explicit.

## 1. Remove the time-only tilt first

For a full affine profile h=A(t,x)+Phi(t,v)-a(t,x)v, fix a reference position x_ref, normally the initial physical position x_0. Set

    psi_t(v)=h(t,x_ref,v)>=0,
    tilde a(t,x)=a(t,x)-a(t,x_ref).

Then

    h(t,x,v)=psi_t(v)+A(t,x)-A(t,x_ref)-tilde a(t,x)v.

Let G(t,y) be one fixed canonical measurable selection from the true global minimizers of psi_t(v)+b(v-y)^2. Completing the square gives the EXACT original minimizing rule

    g(t,x,c)=G(t,c+tilde a(t,x)/(2b)).                  (ACR1)

The time-only part of a is absorbed into the deterministic receiver profile psi; it is not charged as a control. The selection policy is held identical in controlled and uncontrolled schemes. Nonunique minimizers are allowed and no convex combination is substituted for an actual winner.

## 2. The finite-mesh rectification is exact

At an actual mesh state let

    Y_k=C_k+tilde a(t_k,X_k)/(2b),
    V_k=G(t_k,Y_k),        X_(k+1)=X_k+h_k V_k.

After this true selected flight, but BEFORE the fresh Gaussian center increment, choose the predictable drift

    u_k=-[tilde a(t_(k+1),X_(k+1))-tilde a(t_k,X_k)]
                                                       /(2b h_k). (ACR2)

Use the actual center increment h_k u_k+xi_k, where xi_k is fresh N(0,2h_k). Direct substitution then gives

    Y_(k+1)=Y_k+xi_k.                                  (ACR3)

Thus the transformed center is an independent-increment Gaussian walk exactly at the mesh level. Future feedback has not been frozen: it is canceled by an admitted predictable control computed from the actual just-completed flight.

The usual postflight winner used in the Bregman ledger can still be selected before xi_k. Its role in the ledger does not change the algebra (ACR2)--(ACR3).

At a fixed classical field, whenever the admitted limit is taken, the corresponding continuous formula is

    dC_t=sqrt(2)dB_t+u_t dt,
    u_t=-[tilde a_t(t,X_t)+tilde a_x(t,X_t)V_t]/(2b),
    Y_t=C_t+tilde a(t,X_t)/(2b),
    dY_t=sqrt(2)dB_t,       X_t'=G(t,Y_t).              (ACR4)

There is no derivative of G in ACR2 or ACR4. For each fixed time, a scalar convex center potential has at most countably many points of nondifferentiability. The Gaussian center therefore avoids its nonunique minimizing centers for almost every ordinary time, by Fubini. Any fixed actual selector has the same ordinary-time velocity along the rectified center outside that null set. The finite-mesh identity is the primary construction and does not require an unsupported rough Itô formula for a selected branch.

## 3. Energy truncation costs only the actual rectified energy tail

Let the uncapped rectified mesh law be P^rec and its total proposed control energy be

    E_mesh=sum_k h_k |u_k|^2.                          (ACR5)

Define a capped policy as follows. Before each center increment, if applying the proposed u_k would make the accumulated energy exceed a fixed E, set the drift to zero at that step and forever afterward. Otherwise apply u_k. This is predictable and its realized total energy is at most E on EVERY history.

Couple the capped and uncapped rectified constructions using the same initial state, fresh Gaussian increments and actual minimizing policy. They coincide up to the first rejected control. Consequently

    ||P^cap-P^rec||_TV <= P^rec(E_mesh>E),              (ACR6)

where TV is the supremum over measurable events. The same bound holds for endpoints and normalized time-retaining spatial occupations. It is a coupling bound, not a claim that conditioning on a favorable energy event preserves Brownian motion.

If a source or center exit is also imposed, its probability must be added to this comparison loss, or its true exit/cemetery state retained throughout. No original-source budget is asserted for an artificial extension. In a native application, source and receiving compacts are fixed before the classical index and every exit loss must be paid in that order, for example using CEC's own controlled source ledger.

Uniform tightness of E_mesh under the uncapped rectified laws is enough to make ACR6 small after choosing one finite E. A uniform first moment M gives the sufficient bound M/E. The fixed-field continuous energy is

    E_cont=(1/(4b^2))int_0^T
       |a_t(t,X_t)-a_t(t,x_ref)+a_x(t,X_t)V_t|^2dt.    (ACR7)

A continuous estimate can be used only after justifying the fixed-field mesh passage to ACR5, before the native limit. It is not assumed here merely because ACR7 is formally finite at each individual field.

## 4. Quantitative transfer back to the original actual laws

CEC, `scalar_actual_center_controls_and_variation.md`, frozen blob `197fb773018e70af70517f0f6131c9dc064deea5`, proves exact likelihood bounds for these SAME causal policies and energy-capped Gaussian increments. In particular, for the original zero-drift law P^0 and the capped law P^cap,

    E_0[(dP^cap/dP^0)^2]<=exp(E/2).                    (ACR8)

The same inequality holds after any common observation, including normalized time-retaining spatial occupation, by conditional Jensen.

Suppose the two uncapped rectified occupations have common mass at least delta>0. Assume the two energy-tail and genuine-exit losses in ACR6 sum to at most delta/2. Then their capped occupations have common mass delta_cap>=delta/2.

Here is an explicit lower bound for the ORIGINAL occupations. Write L_i=dnu_i^cap/dnu_i^0 and take a common submeasure eta<=nu_0^cap,nu_1^cap of mass delta_cap. Equation ACR8 gives

    nu_i^cap(L_i>M)<=exp(E/2)/M.

With M=4exp(E/2)/delta_cap, restricting eta to the intersection {L_0<=M,L_1<=M} leaves mass at least delta_cap/2. Dividing that restriction by M gives a submeasure of BOTH original occupations. Thus

    overlap(nu_0^0,nu_1^0)
       >=delta_cap^2 exp(-E/2)/8
       >=delta^2 exp(-E/2)/32 >0.                     (ACR9)

This argument retains law/profile identity. It requires only the one-direction second-moment bound, although CEC supplies equivalence in both directions and its own controlled source/receiving ledger. Uniform bounds and coherent marked limits retain the same conclusion in the native passage; a separately constructed Brownian law is not substituted for an original occupation without ACR2 and ACR8.

## 5. The Brownian receiver premise and the exact unpaid input

The deterministic-profile theorem BTA,
`../../2026-11-05-native-overlap/notes/root_brownian_overlap_time_integrated_receiver_seed.md`, blob `92da52c52ae7b3ea5532c520866ffebca2b8a1c7`, supplies positive common endpoint mass for

    x_i+int_0^t G_i(s,c_i+Brownian_s)ds

from its stated common finite initial-position/center bounds and a uniform time-integrated receiver L1 seed for the nonnegative deterministic profiles psi_i. Applying its explicit constants uniformly for t in a fixed [T_0,T_1], T_0>0, gives a common time-retaining spatial occupation component. Its required receiver radius is chosen for the smallest horizon T_0, and the seed is bounded through T_1.

The variance-2 center in ACR3 is harmless but must be scaled correctly: replace v by sqrt(2)u and psi_t(v) by psi_t(sqrt(2)u)/2. The transformed proximal center has standard Brownian variance, and physical positions are scaled by sqrt(2). The overlap mass is unchanged by that coordinate scaling.

BTA's receiver seed is an ADDITIONAL premise here. It concerns psi_i(t,v)=h_i(t,x_ref,i,v) on a fixed reference fiber, not automatically the moving original source fiber. Likewise, PAV's bounds on A_t, a_x and A_x-a_t do not control ACR7. They form a bulk first-order system, but no trace estimate for the squared mixed time-space term along these actual rectified paths has been proved.

Accordingly, ACR closes the law-transfer interface if one proves BOTH a uniform BTA receiver seed and uniform rectified-energy tightness, with genuine exits paid. It does not claim either premise for the unrestricted native pair. AFC handles one stronger proper class directly, without these control hypotheses.
