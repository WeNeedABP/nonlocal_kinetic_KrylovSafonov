# Old Gaussian-born cohorts and bounded self-source approximation

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete actual-law construction; independent audit requested.

This strengthens STG away from the initial time. Every fixed positive
old-birth cohort is equivalent to the entire future actual occupation.
It can therefore serve as a fixed dominating base for a bounded
self-source truncation. The construction has a nonzero initial measure,
uses the actual original paths, and invokes no uniqueness or existence
theorem for an arbitrary Borel martingale problem.

## OBS1. Exact setting and inherited input

Use the fixed-law Gaussian marking construction EBS. The actual process
Z_t=(X_t,V_t), 0<=t<=T, satisfies X'=V and has increment-even predictable
jump row k_t(w) between fixed positive stable bounds. Fresh marking
seeds do not change that process or its controls. The selected receiving
channel has kernel

    J_v(dv') = q h(v) gamma(v') dv',

where h>0 is bounded and gamma is a strictly positive Gaussian density.
It is pointwise dominated by the original jump compensator. Let N_t
count selected jumps, W_t=2^(-N_t), and define

    rho_t = E delta_(Z_t),
    beta_t = E[(1-W_t) delta_(Z_t)],
    nu(dt,dx) = E[W_t h(V_t) delta_(X_t)]dt,
    lambda = (q/2) nu.

Changing W_t to W_(t-) in a dt expression has no effect. The source of
beta is lambda(dt,dx) gamma(v)dv. Its time-zero measure is zero.

If a binary immutable label I is present, assume the exact EBS
readability hypothesis

    I = chi(t,X_t)       for dt dP-almost every (t,path).

Labels are included in all populations below when required. They are
not conditioned into a different underlying unmarked law.

## OBS2. Every fixed old-birth cohort sees every future null set

Fix 0<s<T. For s<=t<=T set

    H^s_t = E[(1-W_s) delta_(Z_t)].                    (OBS2.1)

The weight is fixed after s, so this is a conservative actual sublaw on
[s,T] with initial measure H^s_s=beta_s. For every t>=s,

    H^s_t is equivalent to rho_t.                     (OBS2.2)

The analogous statement holds for full phase occupation dt H^s_t on
(s,T), for its spatial projection, and separately for each nonzero
label population.

Proof. Condition on the full unmarked path and its control. If p_u is
the conditional marking probability at an actual jump time u, the fresh
seeds are independent and

    E[1-W_s | unmarked path/control]
        = 1 - product_(u<=s)(1-p_u/2).                (OBS2.3)

Every actual nonzero jump has p_u>0 because h and gamma are strictly
positive. Moreover sum_(u<=s) p_u<infinity almost surely: its expectation
is the finite selected compensator, at most q s after absorbing the
bound on h into q. The original stable lower bound ensures an actual
jump before every fixed s>0 almost surely. For example the probability
of no jump with size greater than epsilon is at most
exp(-c s epsilon^(-sigma)); let epsilon decrease to zero. Thus the
right side of OBS2.3 lies in (0,1) almost surely.

For every nonnegative future-path functional F,

    E[(1-W_s)F] = E[r_s F],
    r_s := E[1-W_s | unmarked path/control] > 0.       (OBS2.4)

Taking F to be an event at time t, or an occupation integral over a
Borel set, proves exactly the asserted equivalences. This argument
does not assert a deterministic positive lower bound on r_s.

The same calculation shows that H^s is equivalent to beta on all these
future observations. Consequently no future phase or spatial type of
the born population can be supported exclusively by arbitrarily recent
births.

## OBS3. A fixed dominating base for source truncation

Write

    m_H(dt,dx) = dt pi_x H^s_t(dx),    s<t<T.

The EBS source-base equivalence and OBS2 give lambda equivalent to m_H.
Both measures are finite. Therefore there exists a finite strictly
positive Radon--Nikodym derivative

    b(t,x) = d lambda / d m_H,      m_H-almost everywhere.

For n>0 let

    f_n(t,x) = min(1,n/b(t,x)),
    lambda_n = f_n lambda = (b wedge n)m_H,
    epsilon_n = (lambda-lambda_n)(all)
              = integral (b-n)_+ dm_H -> 0.           (OBS3.1)

Choose arbitrary Borel versions outside the common null set. These
versions have no effect on the expected weighted birth sums.

If tau_j is the j-th selected jump of the whole marked path, its birth
weight is c_j=2^(-j). Define on [s,T]

    mu^n_t = H^s_t
       + E sum_(s<tau_j<=t) c_j f_n(tau_j,X_tau_j)
                                             delta_(Z_t). (OBS3.2)

Only original births are thinned, and each birth is thinned once. In
particular this is not recursive branching or a replacement of the
original path dynamics. Since

    sum_(s<tau_j<=t)c_j = W_s-W_t,

we have, for every t in [s,T],

    H^s_t <= mu^n_t <= beta_t,
    mu^n_s = beta_s,
    sup_t ||beta_t-mu^n_t||_TV <= epsilon_n.           (OBS3.3)

The last bound follows by compensating the discarded weighted births;
every discarded descendant retains precisely its discarded birth
weight. There is no exponential-in-n propagation factor. All these
measures, including each colored population, are equivalent on future
phase or spatial observations by OBS2.

## OBS4. A genuinely bounded self-source on each positive subinterval

Let m_n=dt pi_x mu^n_t. Then m_H<=m_n, so

    lambda_n <= n m_H <= n m_n.

Define a_n=d lambda_n/dm_n. The equivalences above imply

    0<a_n<=n       m_n-almost everywhere.              (OBS4.1)

Condition the weighted actual collision measure in OBS3.2 on (t,x,v).
Its Radon--Nikodym row k_n is increment-even and obeys the original
stable bounds. Ito's formula for the actual finite-variation population
weight gives

    (partial_t+v.grad_x-L_(k_n)^*) mu^n
          = a_n(t,x) (pi_x mu^n)(dt,dx) gamma(v)dv,
    mu^n_s=beta_s.                                   (OBS4.2)

In the left side, mu^n denotes dt mu^n_t in the weak equation; the right
side is a spacetime phase measure. Boundary terms are the stated finite
initial and terminal measures. No strong density is assumed.

For the two colors, exact readability implies

    mu^n_i = 1_(chi=i) mu^n,
    (lambda_n)_i = 1_(chi=i) lambda_n.

Their collision measures have the same restriction property. Hence
BOTH colors satisfy OBS4.2 with the SAME k_n and the SAME a_n, with
their respective initial measures beta_i(s). The conditional row need
not agree with that of beta, H^s, another n, or the original unweighted
law. The construction asserts common rows only between the two colors
inside one fixed mu^n.

Thus the bounded-self-source reduction requested in STG is valid on
every positive subinterval, with nonzero initial data and with exact
preservation of all future null sets. The zero-initial-time obstruction
in STG is not removed.

## OBS5. What Duhamel or a ratio argument would still have to prove

Equation OBS4.2 has a bounded positive gain. Algebraically one may write

    L_(k_n) + a_n Gamma
      = [L_(k_n)+a_n(Gamma-Id)] + a_n Id,
    Gamma phi(t,x,v)=integral phi(t,x,v')gamma(v')dv'.

This is the formal reset-generator plus bounded-potential decomposition.
The identity alone does not assert well-posedness of a Borel forward or
backward equation, a common transition operator for arbitrary given
solutions, or a valid ratio renormalization. Any use of those statements
still needs its own proof or an exact source whose hypotheses apply.

Even if such a representation is supplied, bounded self-source and
nonzero initial data do not by themselves mix a merely Borel spatial
label. The source copies the current spatial label to a fresh velocity.
An actual spatial communication or trace theorem is still required.

The total mass of mu^n satisfies

    (mu^n_t)(all) <= (beta_s)(all) exp(n(t-s)),

which is consistent with the construction. As s decreases to zero,
beta_s has mass of order s in EBS. The equivalence constants in OBS2
may deteriorate to zero, so these bounded-self-source populations
cannot be substituted for beta uniformly down to the initial time.

## OBS6. Relation to the quantitative STG error

The discarded post-s birth weight is a nonnegative increasing
finite-variation process with expected terminal value epsilon_n.
Therefore STG6 / BWT gives its time-erased Galilean spatial occupation
an epsilon_n^eta Besov bound, where

    eta = theta/(theta+1+sigma),
    0<theta<min(1,sigma)

is an available PTC exponent. The same applies with deterministic BV
time weights and smooth bounded velocity factors. Its total occupation
mass is at most (T-s)epsilon_n. This remains a time-erased estimate and
does not furnish a joint spacetime trace or uniform recent-age density.

Exact source files:

- EBS: cutoff_gaussian_equivalent_born_source_system.md,
  d48a276fb26ea453e4fd06cc84f6fb9f0cc9977e.
- STG: cutoff_self_source_truncation_and_future_gate.md,
  ed615881ae163dcf61f456ba95c06e783b65ddd9.
- BWT: cutoff_time_erased_bv_weight_translation.md,
  da63e78f05fe42bc9ff150ccdb7eb21534c76419.

The unrestricted Holder target and the fixed-cutoff spatial
communication gate remain open.
