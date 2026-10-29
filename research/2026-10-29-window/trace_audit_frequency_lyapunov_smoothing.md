# Independent audit of the frequency Lyapunov smoothing theorem

Date: 2026-10-29. Auditor: `/root/receiver_trace`.

Audited source:
`binary_frequency_lyapunov_wiener_smoothing.md`, frozen Git blob
`92732d6047a39cd9482d85d8f6a01e712e54442b` (FWL).

Result: **NO_GAP_FOUND in FWL1--6 within their stated Fourier--Stieltjes
scope.** This independently reconstructs the new Lyapunov drift,
finite/infinite dual moment passage, and the smoothing consequence.
It imports the already audited MWP shell integral and CFU actual-law
Fourier representation at their precise hypotheses. It supplies no
bound for arbitrary terminal data using only its supremum norm.

Exact imported sources:

* MWP, `binary_matched_shell_wiener_holder_propagation.md`,
  `0cfe7d7a73a10e9d64e348eb2592b9bf08074b0c`;
  its independent reconstruction is
  `trace_audit_matched_wiener_propagation.md`,
  `1244490d4a425a144477185cfdda252dd9f4b719`.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.

## FLA1. Reconstructing the generator inequality

Write p=1/(1+sigma), q=|xi|^p, R=|eta|+q and, when xi is nonzero,

    y=eta/q,
    Phi=R^kappa exp[-delta arctan(sgn(xi)y)].

On any continuous frequency trajectory, xi is constant and eta'=xi.
Away from the one possible crossing eta=0,

    (d/dr)log Phi
      =kappa xi sgn(eta)/R
            -delta |xi|/[q(1+y^2)]
      <=q^sigma[kappa/(1+|y|)-delta/(1+y^2)].

The path is locally absolutely continuous through eta=0 because q>0;
there is no local-time correction. When xi=0, both xi and eta are
constant between jumps and Phi=|eta|^kappa has zero drift. The function
is allowed to be discontinuous as xi approaches zero: that coordinate
changes only at discrete jumps, where the exact jump difference is
used. No continuous-motion formula differentiates in xi.

The two phase multipliers at a jump have ratio at most exp(pi delta).
MWP's shell estimate therefore gives

    G Phi <= xi partial_eta Phi
             -c_sigma[a0-epsilon exp(pi delta)(1+B_kappa)]
                                                    |eta|^sigma Phi.

The subtraction is the TOTAL event intensity a0 c_sigma |eta|^sigma,
not only the cemetery intensity; this is correct because every event
removes the previous value, while only accepted shifts supply receiver
values. Disjoint shells, the matched bounds on n_j,m_j, and
kappa<2-sigma are exactly the hypotheses that make B_kappa finite and
B_kappa tend to zero with kappa.

Choose delta first with epsilon exp(pi delta)<a0. Then a sufficiently
small positive kappa allows a fixed positive c0 in the displayed
bracket and kappa<=min(delta/4,c0/2). On |y|<=1 the drift is at most
-delta q^sigma Phi/4 before using any stable damping. On |y|>=1,

    kappa/(1+|y|)-c0|y|^sigma
                         <=-c0|y|^sigma/2.

Since R=q(1+|y|), these regions yield G Phi<=-c1 R^sigma Phi.
The bounded phase multiplier converts this to

    G Phi<=-c2 Phi^(1+sigma/kappa).

At xi=0 the same conclusion is direct. At the zero frequency both
sides vanish. All constants can be small, but they are strictly
positive and independent of the head size and current physical time.
No derivative or variation estimate of a clock m_j(t) is required.

## FLA2. The finite-head Dynkin identity is integrable

For a finite head N, each accepted jump changes xi by at most
max_(j<=N)|n_j| and eta by at most sup_(j<=N,t)|m_j(t)|. On a bounded
elapsed interval [0,L], if K is the number of accepted shifts, every
pre- or post-jump frequency satisfies

    |xi|+|eta|<=C_(N,L,theta0)(1+K).

At every event the conditional probability of an accepted shift is
at most epsilon/a0<1. Hence K has a geometric tail, uniformly in the
past, and all its polynomial moments are finite. In particular there
is no infinite accepted-jump accumulation. Event intensity, the
absolute continuous-segment derivative, and jump differences of Phi
have at most polynomial growth in frequency for a fixed finite head.
Their time integrals are integrable. One can therefore first stop
at bounded frequency/count, apply the segment chain rule and jump
compensator identity, and then remove the stops by these bounds.

With value zero at the cemetery, U_N(r)=E Phi(Theta_r) is locally
absolutely continuous and obeys

    U_N'(r)<=-c2 E Phi(Theta_r)^(1+sigma/kappa)
             <=-c2 U_N(r)^(1+sigma/kappa)

almost everywhere. Jensen is applied to the full probability law,
including the cemetery, so there is no missing survival-mass factor.
The scalar comparison gives the claimed bound by the minimum of the
initial value and C r^(-kappa/sigma). The zero initial value is the
absorbing zero frequency and also satisfies it.

## FLA3. Exact monotone passage to all shells

The infinite process and every finite head have the SAME total event
intensity a0 c_sigma |eta|^sigma. A head omits the shift channels j>N
and assigns their rates to killing. Thus it can be coupled to the
infinite process by killing at its first omitted-shell accepted shift.

At an elapsed time r, its nonnegative payoff is exactly the infinite
process's payoff times the indicator that every accepted shift before
r has index at most N. This remains true on paths that the infinite
process kills: both terminal payoffs are then zero. The indicators
increase to one on every surviving infinite path, because that path
has only finitely many accepted shifts. Monotone convergence proves
the infinite-head moment bound. No uniform-in-N polynomial moment
estimate and no unbounded infinite-process Dynkin theorem is assumed.

## FLA4. The norm and time direction of the consequence

CFU's absolutely convergent interaction expansion is the signed
killed-dual expectation, with (-1)^K attached to K accepted shifts.
Taking an absolute value after subtracting two initial plane-wave
payoffs is legitimate. For the kinetic distance

    d_k(z,z')=|x-x'|^(1/(1+sigma))+|v-v'|,

one has, for 0<kappa<1,

    |exp(-i theta.z)-exp(-i theta.z')|
                  <=2[R(theta)d_k(z,z')]^kappa.

For R d_k<=1 this follows from
|eta(v-v')|<=R d_k and |xi(x-x')|<=(R d_k)^(1+sigma);
for R d_k>=1 use the bound 2. The infinite-dual moment estimate
therefore gives the uniform positive-time initial-state Holder
seminorm of each terminal Fourier mode stated in FWL5.2.

Integrating those mode bounds requires the UNWEIGHTED total variation
of a representing Fourier--Stieltjes measure. Fubini is valid because
the measure is finite and the mode estimates are uniform. A family
of single modes consequently has a uniform positive-time bound,
independent of terminal frequencies. General bounded functions do
not have a Fourier--Stieltjes norm controlled by their supremum norm.
No such replacement appears in the audited proof.

For start-time continuity, the Markov identity compares
P_(s,t)phi(z) with P_(s+h,t)phi(Z_(s+h)). On intervals a positive
distance from t, the already obtained spatial bound is uniform. The
stable upper bound with kappa<sigma controls velocity increments by
h^(kappa/sigma); the deterministic transport on bounded initial
velocity sets supplies h^(kappa/(1+sigma)). This gives the stated
Euclidean spacetime exponent. The inhomogeneous estimate integrates
r^(-kappa/sigma), which is finite precisely because kappa<sigma.

These facts support the stated exclusion of a single-plane-wave or
bounded-Fourier--Stieltjes-norm counterexample inside the matched
geometry. They do not prove the repository's bounded-data theorem,
and they are compatible with singular forward spatial endpoints.
