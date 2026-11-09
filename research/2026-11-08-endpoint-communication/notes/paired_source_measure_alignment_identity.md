# Same-row cancellation and the cost of actual source recoloring

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: PSMA. Status: **WRITTEN EXACT ALIGNMENT IDENTITIES AND ACTUAL-SOURCE COST; independent audit requested.**

This note records the precise measure mismatch in ARFB and tests two proposed ways to remove it. An instantaneous genuine velocity reset leaves the physical spatial birth measure unchanged. Recoloring a low-height source receiver instead has a paid small-mass cost. Neither observation rules out communication after actual future transport.

## 1. Same original row, different fan measures

Use ARFB's same original row k for both profiles, and write

    Sigma=h_0+h_1,
    C_rho[f]=L_(k,|w|<=rho)f,
    dmu_i=psi(t)eta_i(x-x_i-tv)1_(B_V)(v)dt dx dv.

The measures already include ARFB's deterministic time weight. The signed tests are K_i=int C_rho[h_i]dmu_i. Literal linearity in the tested function gives

    K_0+K_1
       =int C_rho[h_0]d(mu_0-mu_1)
          +int C_rho[Sigma]dmu_1,                    (PSMA1)

or, symmetrically,

    K_0+K_1
       =(1/2)int C_rho[h_0-h_1]d(mu_0-mu_1)
          +(1/2)int C_rho[Sigma]d(mu_0+mu_1).         (PSMA2)

No row has been transposed or translated in these identities. For Sigma=alpha^(-1)+2K_native Q, the constant part has zero collision. On the fixed classical compact the remaining core term of Q is bounded by C rho^(2-sigma), with its true barrier derivatives and fixed row upper bound included. The only potentially large term in PSMA1 is therefore the original profile tested against the DIFFERENCE of the two source measures.

If mu_0=mu_1, the original paired core cancels up to that known barrier term. For the useful different native initial anchors, equality of these measures is not supplied.

## 2. Sliding an anchor does not commute the receiver row

For clarity take the same initial mollifier eta and let x_theta=x_0+theta a, a=x_1-x_0. Then exactly

    eta(x-x_0-tv)-eta(x-x_1-tv)
       =int_0^1 a dot grad_x eta(x-x_theta-tv)dtheta. (PSMA3)

On a time interval bounded away from zero,

    grad_x eta(x-x_theta-tv)=-(1/t)grad_v eta(x-x_theta-tv).

A velocity integration by parts would therefore differentiate C_rho[h] in its SOURCE velocity, together with the derivative of the velocity cutoff. In the original nonsmooth-row class this is only a distributional derivative; there is no uniform bound for it. It cannot be replaced by C_rho[grad_v h]. If the velocity cutoff is 1_(B_V), its boundary distribution must also be retained; replacing it by a smooth cutoff only makes that additional term explicit.

Equivalently, moving C_rho onto a receiver test creates the true adjoint row. Increment evenness at the incoming source does not give a bound on that adjoint derivative. Thus PSMA3 is an exact measure deformation, not a paid small error. The 1/t factor also prevents applying this particular formula at the initial time without a separate initial face.

## 3. Genuine velocity resets do not align spatial birth measures

Consider one conservative actual kinetic law with immutable tag i, X'=V, and a genuine marked source of constant rate kappa and predictable velocity-mark law Gamma_s(dw). The source may depend on its physical history but is only a marking of existing jumps. Its total rate is kappa under each tag.

At a source time, X does not jump. For any bounded measurable spatial test f,

    (1/kappa)E sum_(source s)1_(I=i) f(s,X_s)
          =int E[1_(I=i)f(t,X_t)]dt.                 (PSMA4)

The mark distribution has disappeared because its integral is one. Consequently the tagged spatial birth measure is the tagged ordinary spatial occupation, regardless of the chosen bounded mean reset of velocity. A reset can modify the genuine future population; it does not create spatial overlap at the instant of birth if the old spatial measures did not already overlap.

A nonconstant source rate inserts its actual predictable rate weight in PSMA4. Thinning can select submeasures of old spatial occupations, but cannot create a common spatial component from disjoint supports at birth. This observation does not exclude future source-to-current communication.

## 4. Recoloring a genuine source receiver has a paid cost

Let a genuine actual old-color law carry profile h_i>=0, and let tau be its original validity stop. The source uses the original true postvelocity, including a possible jump exit. Assume its fixed mark law is dominated by

    Gamma_s(dw)<=C_Gamma g(w)dw,

where g is a fixed even probability density and g(w)<=C_g nu(w). A fixed bounded source channel is a standard example. Suppose the SAME actual old-color law has the receiving ledger

    E int_0^tau [h_i(t,X_t,V_t)+P_i(t)]dt<=B_i,
    P_i=int(delta_w^2 h_i(t,X_t,V_t))_+nu(dw).         (PSMA5)

The true postsource receiving value is paid directly. Evenness of g and nonnegativity give

    int Gamma_s(dw)h_i(t,x,v+w)
       <=C_Gamma[h_i(t,x,v)+(C_g/2)P_i(t)].           (PSMA6)

Predictable compensation therefore gives

    (1/kappa)E sum_(source s<=tau)
        h_i(s,X_s,V_s)
                <=C_Gamma max(1,C_g/2) B_i.          (PSMA7)

Here V_s is the TRUE postjump velocity. The predictable prealive convention includes a source that causes exit, and its receiving value has not been replaced or dropped.

Suppose one now proposes to assign the OPPOSITE color j at such a poststate and keep only assignments with h_j(s,X_s,V_s)<=H. If the original complementarity h_i+h_j>=alpha^(-1) holds there, then

    h_i(s,X_s,V_s)>=alpha^(-1)-H.

For alpha^(-1)>H, PSMA7 proves the quantitative bound

    (1/kappa)E sum_(source s<=tau)
      1_{opposite assignment, h_j(post)<=H}
       <=[C_Gamma max(1,C_g/2)B_i]/[alpha^(-1)-H].    (PSMA8)

For fixed source parameters, B_i and H, this normalized recoloring mass is O(alpha). The same estimate applies to the first such reassignment by stopping the old law at that event. It does not require a future law after reassignment to be identified with the old one.

At a recoloring without a simultaneous phase change, the direct height increment is also explicit: if the old height is at most H, then

    h_j-h_i>=alpha^(-1)-2H.                           (PSMA9)

A fixed positive mass cannot be freely relabeled while retaining bounded old and new profile heights.

PSMA8 is specifically an actual finite-rate source-event statement with a receiving budget. It is not a bound on continuous-time winner reselections or on mesh switch counts, and it does not remove their separate trace problem. If source rates, receiving domination constants or height caps vary with alpha, their actual dependence must be retained.

## 5. What a genuine common source construction would still need

A common spatial occupation component created AFTER actual source flights would remain useful. It must be obtained from the same actual continuations and then carry the correct profile/receiving budget, or an explicitly paid law comparison. PSMA4 does not create it at birth, and PSMA8 prevents an arbitrary tag reassignment from substituting for it.

If a proposed pair uses different controlled rows k_i^actual rather than the shared original row, then PSMA1 has the additional exact terms

    sum_i int [L_(k_i^actual,core)-L_(k,core)]h_i dmu_i. (PSMA10)

Even equality of the measures would not cancel these terms. The predictable sign-control law in RTC has its own legitimate curvature ledger, but that ledger cannot be declared to be the original-row core test in ARFB without accounting for PSMA10 and the measure difference.

The remaining constructive question is a same-law source-to-current mechanism that aligns a positive spatial component while keeping its immutable tags and the correct original-profile costs. No such mechanism is supplied here.

Exact related sources:

- ARFB: `annular_receiver_future_buffer_signed_test.md`, blob `1e77e7d66c7b61723c54db33bf6305ee6b55e7f4`.
- ARSC: `annular_receiver_signed_core_fan_criterion.md`, blob `b9df4e5e82114ded81e061d203e6d049b766df6c`.
- RTC: `raw_tsc_cohort_decoder_and_copy_current_gate.md`, blob `63823e2abd360d50e506a018ab3124928fd72626`, read for its actual sign-control-law distinction. PSMA4--10 were proved directly above from their explicit actual-law premises; no quantitative RTC ledger was reassigned to an original-row fan.

No historical source or shared navigation file was modified.
