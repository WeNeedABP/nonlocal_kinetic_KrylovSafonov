# Continuous focal packets improve actual spacetime Fourier decay

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new unrestricted ACTUAL-LAW Fourier estimate; author checked,
independent audit requested. This is not an occupation-density theorem
or a resolution of the exact classical Holder target.

Exact sources read in full:

* PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
* GFD, `../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`,
  `efcc403996c11ec64ed7254e4ba93ea088fe686f`.
* PGB, `trace_actual_focal_packet_gram_budget.md`,
  `d03ddbfbb973168b3098cf975434200fb04d8062`.

The continuous packet avoids PGB's periodization and moment loss.
Its real-frequency Gram bound uses PTC directly. A continuum of
staggered focal endpoint identities then gives a stronger power than
GFD4's off-resonance/independent-copy argument, with original bounds.

## CPG1. Actual-law conclusion

Let (X,V) be any conservative actual kinetic law in R^d, with X'=V,
zero symmetric-truncation velocity drift, no continuous velocity
martingale, and predictable increment-even compensator

    lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma),
    0<sigma<2.

The coefficient can depend on the entire original history. Let J be
initially measurable, complex, and |J|<=1. No initial moment, density,
Markov property or coefficient Fourier representation is assumed.

Let 0<beta<1 be any PTC velocity-projection exponent for these ORIGINAL
stable bounds (reduce its stated exponent if necessary). Put p=1+sigma.
For every buffered interval [a,b] subset (0,T), every unit vector e,
and N>=1,

    int_a^b |E[J exp(i N e.X_t)]|^2 dt
                     <=C_(a,b,T) N^(-beta/(1+sigma)).   (CPG1.1)

More locally, write L=N^(1/p), tau=L^(-sigma). If a window
[t0,t0+tau] and its preceding tau buffer lie inside a fixed positive-
time strip [a0,T], then

    int_(t0)^(t0+tau) |E[J exp(i N e.X_t)]|^2 dt
                         <=C_(a0,T) tau L^(-beta).      (CPG1.2)

Constants are uniform over the actual law and its initial probability.
They may depend on the original structural parameters and the displayed
physical buffers. The estimate uses neither a doubled relative process
nor a moment bound needed to periodize velocity.

## CPG2. Real-line continuous packet inequality

Let U be a real random variable satisfying

    sup_c P(|U-c|<=r)<=C0 r^beta,       0<r<=1,
    0<beta<1.                                          (CPG2.1)

For every real interval I of length L>=1, every square-integrable
complex random variable C, and every real random phase A,

    int_I |E[C exp(iA+i eta U)]|^2 deta
                             <=C1 L^(1-beta) E|C|^2.   (CPG2.2)

All correlations among C,A,U are allowed. To prove it, condition
C exp(iA) on U. The resulting g in L2(mu), where mu=Law(U), has
norm at most ||C||_L2. The operator

    Tg(eta)=int g(u)exp(i eta u)mu(du),       eta in I,

has positive operator T*T on L2(mu), with kernel

    K_I(u,u')=int_I exp(i eta(u-u'))deta,
    |K_I(u,u')|<=min(L,2/|u-u'|).

The diagonal uses the value L. Uniformly in u, the part |u-u'|<=1/L
has integral at most C0 L^(1-beta). On the annuli
2^j/L<|u-u'|<=2^(j+1)/L<=1, the bound is at most

    C C0 L^(1-beta) 2^(-j(1-beta)).

Their geometric sum is finite. Any leftover annulus straddling radius
one, and the remaining far region, lie in |u-u'|>=1/2 and together
contribute at most four. The same estimate holds in the other kernel variable.
The elementary Schur bound therefore gives

    ||T*T||_(L2(mu)->L2(mu))<=C1 L^(1-beta),

proving CPG2.2. This argument uses the real line, not a circular
projection, so no tail truncation or initial velocity moment appears.

Apply this with U=e.V_s. PTC supplies CPG2.1 uniformly for s in any
fixed positive-time strip. Its uniformity over e follows by projection
of the original stable bounds, exactly as in PTC5.

## CPG3. Coefficient forcing in a continuous packet

For a fixed observation frequency N and a unit e, consider at physical
time s the packet

    B_s(eta)=E[J exp(i N e.X_s+i eta e.V_s)].

For each original mark w the coefficient-weighted packet

    B_(s,w)(eta)=E[J k_s(w)
                              exp(i N e.X_s+i eta e.V_s)]

satisfies, on every interval I of length L>=1,

    ||B_(s,w)||_(L2(I))<=C Lambda L^((1-beta)/2),        (CPG3.1)

where k_s(w)=K_s(w)|w|^(d+sigma). This is CPG2.2 with the arbitrary
bounded random variable C=J k_s(w) and common phase A=N e.X_s.
It uses the ORIGINAL law and the ORIGINAL possibly history-dependent
coefficient row. In particular no velocity derivatives of k are used.

If I is contained in [-M,M], M>=1, then Minkowski gives

    ||int (1-cos(eta e.w))B_(s,w)(eta)nu(dw)||_(L2(I))
              <=C Lambda M^sigma L^((1-beta)/2).        (CPG3.2)

Indeed the deterministic diagonal multiplier is bounded by
C min(M^2|w|^2,1), whose full stable integral is C M^sigma.
This pays both small and large marks and is valid in every dimension.
Using k_s-a0 instead gives the same bound with its pointwise amplitude
in place of Lambda; no absolute Fourier budget is required.

## CPG4. A continuum of exact free-characteristic identities

Fix a target time interval I_T=[t0,t0+tau], where tau=L/N=L^(-sigma)
and L=N^(1/(1+sigma)). Set s0=t0-tau and suppose s0>=a0>0.
For each T in I_T and s in [s0,T], define

    F(T,s)=E[J exp(i[N e.X_s+N(T-s)e.V_s])].            (CPG4.1)

For a fixed T the bounded test has exact transport cancellation:

    (partial_s+V_s.grad_x)
          exp(i[N e.x+N(T-s)e.v])=0.

Its remaining original-generator drift is bounded in absolute value
by C Lambda |N(T-s)|^sigma<=C Lambda(2L)^sigma. Localization and
bounded convergence therefore give an absolutely continuous function
of s, with

    partial_s F(T,s)
       =-int (1-cos(N(T-s)e.w))
           E[J k_s(w)exp(i[N e.X_s+N(T-s)e.V_s])]nu(dw). (CPG4.2)

This calculation needs no first moment of V: the transport terms
cancel BEFORE expectation. The initially measurable factor J is
retained in the original martingale filtration. The identities hold
for every fixed T and almost every s; bounded integrability also
permits their use for almost every pair (T,s) by Fubini.

At s=s0, the velocity-frequency variable eta=N(T-s0) ranges over an
interval of length L, contained in [L,2L]. CPG2.2 gives

    ||F(.,s0)||_(L2(I_T))<=C N^(-1/2)L^((1-beta)/2).   (CPG4.3)

For fixed s in [s0,t0+tau], retain only T>=s. Their frequency interval
eta=N(T-s) has length at most L and is contained in [0,2L]. Enlarge
it to an interval of length L if needed. The change dT=deta/N and
CPG3.2 give

    ||1_(s<=T) partial_s F(T,s)||_(L2(I_T))
                  <=C Lambda N^(-1/2)
                                  L^(sigma+(1-beta)/2). (CPG4.4)

The endpoint value is G(T)=F(T,T)=E[J exp(i N e.X_T)]. For almost
every T, integrate CPG4.2 from the COMMON time s0 to its own T.
Minkowski in L2(I_T), with the mask already retained in CPG4.4,
therefore gives

    ||G||_(L2(I_T))
       <=||F(.,s0)||_L2
          +int_(s0)^(t0+tau)
                 ||1_(s<=T) partial_s F(T,s)||_L2 ds
       <=C N^(-1/2)L^((1-beta)/2)
                         [1+Lambda (2tau)L^sigma]
       <=C N^(-1/2)L^((1-beta)/2).                    (CPG4.5)

Since N=L^(1+sigma), its square equals C tau L^(-beta), proving
CPG1.2. The target-dependent affine slice was kept throughout;
it was not replaced by a fixed velocity-frequency slice.

## CPG5. Global buffered interval and comparison with GFD

For N large enough that tau<=a/2, partition [a,b] into intervals of
length tau and at most one shorter interval. Apply CPG1.2 on each,
using the preceding tau buffer and the common PTC time buffer a/2.
The last shorter interval can be bounded by a full interval of length
tau within a slightly larger fixed physical strip; alternatively use
the proof on the shorter target interval with the same preceding tau.
There are at most (b-a)/tau+1 such pieces. Thus

    int_a^b |G(t)|^2dt
                  <=C[(b-a)+tau]L^(-beta)
                  <=C_(a,b,T) N^(-beta/(1+sigma)).

The bounded range of remaining N is paid by |G|<=1, proving CPG1.1.
All time buffers can be chosen strictly inside the original horizon.

GFD4 had exponent beta_rel/(1+sigma+beta_rel), with beta_rel arising
after doubling the stable constants in an independent relative process.
CPG instead uses an original-law velocity exponent and obtains
beta/(1+sigma). When the same admissible projection exponent is used,
the denominator improvement is strict. No comparison between differently
chosen nonoptimal PTC exponents is required for the theorem itself.

The gain is a nonnegative squared-characteristic bound with the
observation time kept exactly. It also supplies the rough coefficient-
weighted packet estimate CPG3, beyond GFD's C2 velocity tests.

## CPG6. Remaining mathematical obligation

The exponent beta/(1+sigma) is positive but less than one. Even in
d=1 it does not make the spatial characteristic square-integrable
over all spatial frequencies. Singular spatial occupation measures
remain compatible with this estimate. In higher dimensions it is
likewise not a spatial density assertion.

It can replace the GFD exponent in sufficient sparse-spectrum criteria
such as BCS/SDH and strengthen corresponding exceptional-frequency
or sampling diagnostics. It does not bound an arbitrary collective
nonlinear decoder, nor pay the positive-age posterior transition
action by the vanishing original color jump energy. Those are still
the target-closing obligations. No complete solution is claimed.
