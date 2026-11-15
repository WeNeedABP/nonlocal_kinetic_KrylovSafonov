# An averaged bad-fiber criterion for actual projected occupation

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **BFT**, version 1.
Status: complete conditional auxiliary estimate; independent audit requested.
The new input below is NOT proved for the native failure population.

This records the precise weaker premise that can replace FPI's uniform
slab deficit. All moment equations remain those of the original actual
law. Bad fibers are removed only after applying compensated integrability
to the complete moment tensor, so no derivative of a bad-set indicator
or hidden killing term is introduced.

## 1. Actual law and the proposed quantitative input

Use FPI's unweighted actual occupation nu(dt,dx,dv), spatial projection
mu(dt,dx), and exact conditional velocity law pi_(t,x). The law has
X'=V, original even stable-comparable jump characteristics, the true
endpoint convention, and a finite beta-moment budget K_beta as in FPI,
where

    0<beta<=min(1,sigma).

For the automatic stable moment estimate use beta<sigma; beta=1 is
automatic when sigma>1. Keep any explicitly assumed endpoint moment
when beta=sigma. A finite source mixture is permitted with its actual
birth and terminal currents and the corresponding summed budget.

Fix a structural r>0 and define the exact-fiber slab deficit

    b_r(t,x)=inf_(|e|=1,c in R)
                      pi_(t,x){v: |e.v-c|>r}.             (BFT1)

Use a measurable version. For example the complementary supremum of
closed-slab probabilities is Borel by taking maxima on compact center
ranges and then their increasing limit; the parameter sphere is compact
and the closed-slab probability is upper semicontinuous jointly under
weak convergence of the probability and of its slab parameters.

Suppose the following BAD-FIBER MASS estimate is available for the SAME
actual occupation, with theta>0, q>=0, A<infinity and epsilon>=0:

    mu{b_r<eta} <= A eta^theta+epsilon eta^(-q),
                                  0<eta<=1/2.            (BFT2)

This is the unproved native premise. It is not a consequence of a
positive spatially averaged variance alone. Put

    H=1+Lambda T+K_beta,
    kappa=beta theta/[(d+beta)theta+d],
    p_*=1/(1-kappa)=1+beta theta/[d(theta+1)].              (BFT3)

Then there is C, depending only on the displayed structural data,
r,theta,q,A,H and the fixed total source normalization, such that for
every Borel E in physical spacetime with |E|<=1,

    mu(E) <= C |E|^kappa
                       +C epsilon^[theta/(theta+q)].     (BFT4)

For q=0 the defect exponent is one. The assertion can be interpreted
with a larger C when epsilon>=1; the useful case is epsilon<=1.
If epsilon=0, mu is absolutely continuous and its density belongs to
weak L^(p_*), hence locally to every strong L^p with 1<=p<p_*.

## 2. Apply the complete moment current before restricting fibers

Let chi_R be FPI's smooth velocity cutoff, equal to one on B_R and
zero outside B_(2R), and put a(v)=(1,v). Form the COMPLETE tensor

    M_R=integral chi_R(v) a(v) tensor a(v) nu(dt,dx,dv)
        =A_R mu,
    A_R=integral chi_R(v) a(v) tensor a(v) pi_(t,x)(dv).

Its divergence contains the original birth, endpoint and full
velocity-generator terms. FPI's componentwise affine Serre estimate
gives, for p_0=(d+1)/d and the determinant-root density w_R,

    integral w_R^p_0 <= C H^p_0 R^(1-beta),       R>=1.    (BFT5)

This is precisely where the beta moment and original physical
martingale identities enter. There is no restricted law in BFT5.

Define the good set only NOW:

    G_(eta,R)={b_r>=eta}
                   intersect {pi_(t,x)(|v|>R)<=eta/2}.

Markov's inequality in the actual conditional distribution gives

    mu(G_(eta,R)^c)
       <=A eta^theta+epsilon eta^(-q)
                          +2 K_beta eta^(-1)R^(-beta).   (BFT6)

On G_(eta,R), for every affine velocity slab, at least eta/2 of
the original conditional mass lies in B_R outside that slab. The
normalized cutoff law therefore has covariance bounded below by
(eta r^2/(2m_R))Id, where m_R=int chi_R d pi>=1-eta/2>=1/2.
The block determinant identity gives

    det A_R >= m_R (eta r^2/2)^d >=c_r eta^d.             (BFT7)

Consequently the singular part of mu restricted to this good set
vanishes, and BFT5 followed by Holder gives

    mu(E intersect G_(eta,R))
       <=C H eta^(-d/(d+1))
          R^[d(1-beta)/(d+1)] |E|^[1/(d+1)].              (BFT8)

The restriction in BFT8 is purely a measure inequality obtained from
the complete determinant estimate. Neither M_R nor its divergence
was multiplied by 1_G before differentiating.

## 3. Optimize the velocity cutoff, then the fiber threshold

Combine BFT6 and BFT8. For 0<|E|<=1 and 0<eta<=1/2 choose

    R=(eta |E|)^[-1/(d+beta)] >=1.

The last term in BFT6 and the term in BFT8 then have the same powers:

    mu(E) <= A eta^theta+epsilon eta^(-q)
           +C H eta^[-d/(d+beta)] |E|^[beta/(d+beta)].     (BFT9)

When epsilon=0, set

    eta=|E|^[beta/((d+beta)theta+d)]

whenever that choice is at most 1/2. Both surviving terms become
C|E|^kappa. The remaining bounded-volume range follows by enlarging
C and using the total occupation mass. The same argument with
|E|=0 and then eta->0 proves absolute continuity directly.

For positive epsilon sufficiently small, choose eta to be the larger
of the preceding volume choice and epsilon^[1/(theta+q)], again in
the range eta<=1/2. Since the last term in BFT9 decreases in eta,
it is no larger than the volume contribution just computed. Moreover

    eta^theta <= |E|^kappa+epsilon^[theta/(theta+q)],
    epsilon eta^(-q)<=epsilon^[theta/(theta+q)].

This proves BFT4. Thresholds exceeding 1/2 are absorbed into the
total mass bound by a fixed increase of C. At |E|=0, first send
R to infinity at a fixed eta in BFT6--8, then use the same defect
choice; the possible singular mass is at most
C epsilon^[theta/(theta+q)].

The set inequality at epsilon=0 implies weak L^(p_*) by applying it
to density superlevel sets. The exponent in BFT3 follows from

    1-kappa=d(theta+1)/[(d+beta)theta+d].

## 4. What a native energy bound would have to pay

If a native sequence has uniform actual source/moment budgets and
an estimate BFT2 with epsilon_n->0, BFT4 yields an asymptotic
small-set modulus for the spatial occupations. For any weak limit,
apply the uniform bound first to open sets of finite volume and use
Portmanteau, then regularity of Lebesgue measure, to obtain the same
zero-defect absolute-continuity bound. This is a precise possible use
of a physical-energy error in the bad-fiber estimate.

The limiting density statement by itself is not a two-color overlap
theorem. Distinct colors may have disjoint positive density supports;
CAO's open-region common ellipticity or a separate paid communication
argument is still required. A positive average of b_r only certifies
a positive nonflat portion, whose projection is absolutely continuous
by the same COMPLETE-tensor restriction; it does not give BFT2 or
an arbitrary-small-set bound for the whole population.

The already audited WVP actual-law moment identity has strictly
positive variance production and the signed transport term

    -2 rho_r C_r : grad_x b_r.

Its bound uses r^(-1)int rho_r (tr C_r)^(3/2), a spatial regression
commutator. No bound of that term by the full native label energy,
and no consequent estimate BFT2, has been established here. The
stopped-front example SFD additionally prevents an unconditional
uniform pointwise premise after a fixed velocity stop. Neither fact
is a counterexample to BFT2 on the current complete native population.

## Exact provenance

- FPI: `alternate_affine_compensated_integrability_from_exact_fiber_spread.md`,
  blob `33dc01e04581a0e1cd37b03fe72d82fba0ddb18b`.
- Independent FPI audit:
  `../audits/spatial_audit_affine_fiber_compensated_integrability.md`,
  blob `4c9379ddb686d17182e79f9036b666c10a027c45`.
- WVP: `../../2026-10-28-window/weighted_velocity_variance_production.md`,
  blob `27e52adeddb792386f171ec2e2f4fda440e605af`, and full independent
  audit `weighted_velocity_variance_production_audit.md`, blob
  `e83e2abda517b020ad856dc2cfc1fbada7c8132e`.
- NGB (the older noisy-observation note, not the Bellman NGB):
  `../../2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md`,
  Section NGB5 already combines a covariance determinant tail with
  compensated integrability for a BLURRED law, retaining its spatial
  noise loss. BFT is the unblurred ACTUAL-fiber conditional criterion
  with fractional velocity moments and a native-error placeholder;
  it does not remove that older noise loss or prove its premise.

The WVP source and audit were read in full before proposing this
criterion. No claim is made that positive variance production or a
frozen observation posterior supplies BFT2.
