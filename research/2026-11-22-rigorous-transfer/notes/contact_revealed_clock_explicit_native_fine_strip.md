# An explicit native fine strip for the revealed capped covariance

Date: 22 November 2026. Author: /root/contact_envelope.
Identifier: **RCT35**.
Status: proved conditional-Gaussian tail and native observation corollary.
Independent audit requested. No excess-current estimate is asserted.

## 1. Exact observer and positive moment input

Use the COMPLETE CFC35 source
challenge_capped_future_covariance_superpolynomial_passive_face.md,
exact **9b4d41fb047eb8281481c3d0de39505b6f4ad87a**,
and the actual one-history interface RTO35,
contact_revealed_capped_observer_actual_history.md,
exact **b892602da21bb595d11a16dc13a3cc885e57455c**.
Keep its fixed variance-cap amplitude A>0, bounded calendar strip
[0,S], and clock intensity c=kappa_R a in [a/2,a].

Write tau=T-t, beta_s=sigma/2, and let V_tau be the scalar capped
variance obtained by omitting L_u L_u^T from Gamma_t^T. CFC's
exact scaling says

    V_*=tau^(-2/sigma)V_tau

has a law independent of tau. Its Poisson variance jumps are bounded
by A, their total first moment is finite, and for every fixed
theta>0,

    sup_(c in [a/2,a]) E exp(theta V_*)<infinity.              (C1)

The uniformity follows directly from the Poisson exponential
formula: its exponent is linear in c and c<=a. This uses a fixed
A; no amplitude limit is taken.

Since |L_u| is bounded on [0,S],

    tau^(-2/sigma) Gamma_t^T <=C_S V_* I                     (C2)

as quadratic forms. This bound is uniform over the terminal band.

## 2. Exponential tails for the actual Gaussian mixture

Conditional on Gamma, let Z be the centered phase Gaussian with
covariance Gamma, exactly the observation noise used in RTO.
For any unit coordinate vector e and any fixed lambda>0,

    E exp[lambda e.Z/tau^(1/sigma)]
      =E exp[(lambda^2/2)tau^(-2/sigma)e.Gamma e]
      <=E exp[(lambda^2 C_S/2)V_*]<infinity.                  (C3)

The same bound holds with the negative sign. Thus in phase dimension
n=2d a coordinate Chernoff bound gives constants C_0,c_0>0 with

    E_Gamma P(|N_Gamma|>=d/2 | Gamma)
       <=min{1,C_0 exp[-c_0 d/tau^(1/sigma)]},  d>0.          (C4)

For example fix lambda=1 and use that one coordinate has magnitude
at least d/(2sqrt(n)). All constants depend on fixed A,a,S,d,sigma,
but are uniform in R through c in [a/2,a].

This is a tail of the ACTUAL covariance-mixed Gaussian channel.
It does not identify that channel with one deterministic Gaussian.
In particular its displayed exponent is linear in the intrinsic
distance d/tau^(1/sigma), not quadratic.

## 3. Insert the low-height native decision

Read and use JLD35,
communication_low_height_decision_improved_native_scale.md,
exact **10ec603e4bd4e66118188500458521dd586da1cd**.
Its low-height level satisfies L comparable to H/R and its native
same-time Euclidean low-set gap obeys

    d_L>=c exp(-C H/R)                                      (C5)

in the regime R sufficiently large and H/R sufficiently large.
The common free chart changes only bounded structural constants.

Keep the ZBF common buffer b(t), with fixed
0<b_*<=b(t)<=b^* on the terminal band, and beta_h=B/H.
For sufficiently large H its fixed-gray deficit satisfies

    R(1+ell)[1-exp(-beta_h b(t))]>=c_* R/H.                  (C6)

JLD's exact observation inequality holds at EACH covariance.
Average it, retain its nonpositive gray term, and apply C4--C6.
For every probability prior,

    Fhatbar_R(t,T;mu)
       <=C_1 exp[-c_1 d_L/tau^(1/sigma)]-c_* R/H.            (C7)

Therefore there are constants c,C>0, independent of the classical
approximation, H and R in this regime, such that

    0<tau<=tau_(H,R)^cap
       := c exp(-C H/R)/[1+log(H/R)]^sigma                   (C8)

implies

    Fhatbar_R(t,T;mu)<=-(c_*/2)R/H<0                        (C9)

for EVERY probability prior and every terminal in the fixed band.
To verify C8, put J=H/R. It suffices to require
c_1 d_L/tau^(1/sigma)>=log(2C_1 J/c_*); use C5 and absorb fixed
constants into 1+log J.

If a low set is empty, JLD already gives the same conclusion with
zero classification error; no gap estimate for that empty pair is
needed.

## 4. Exact scope

The deterministic Gaussian strip in JLD has denominator
[1+log(H/R)]^(sigma/2). The revealed capped-covariance strip proved
here has denominator power sigma. These two estimates must not
be interchanged. Both have logarithmic age length O(H/R), with
the displayed smaller logarithmic corrections.

For each fixed H,R, the one-sided positive-part multiplier applied
to Fhatbar_R vanishes identically on the uniform strip C8.
Consequently RTO's bounded-continuous terminal objective, actual
one-history optimizer and matching source-completed floor/copy
comparison all remain valid, now with this explicit native scale.

No comparison for NCA's selected excess-row/material current has
been proved. In particular C8 alone supplies neither an adverse
current coefficient uniform in R nor a paid history measure.
Any use in a terminal clock must retain those as separate premises.

This note was preserved through the GitHub blob API during the
observed execution-environment outage. No local save, branch
update, or target resolution is claimed.
