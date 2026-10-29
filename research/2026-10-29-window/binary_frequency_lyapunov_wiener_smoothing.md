# A killed-frequency Lyapunov function gives positive-time Wiener smoothing

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** new strengthening of MWP, author reconstructed;
independent review requested. It supplies a uniform positive-time
Holder bound for Fourier--Stieltjes terminal data, including each
individual plane wave independently of its frequency. Its norm is
still stronger than the L_infinity norm required by the exact target.

## FWL1. Keep the actual matched-shell coefficient

Use MWP1's coefficient and exact actual law:

    k(t,x,v,w)=a0+epsilon sum_j
                      cos(n_j x+m_j(t)v)1_(E_j)(w),
    0<epsilon<a0,
    |n_j|<=C_n M_j^(1+sigma),  |m_j(t)|<=C_m M_j,
    E_j={M_j^(-1)<|w|<2M_j^(-1)} disjoint.

The unique law and its finite-head approximations are those of CFU.
Let p=1/(1+sigma) and R(xi,eta)=|eta|+|xi|^p. The positive killed
frequency process used here is the absolute version of CFU4:
physical time runs backward, its continuous motion is

    d xi/dr=0,  d eta/dr=xi,

and its genuine shifts have rates

    (epsilon/2)ell_j(eta) for
             (xi,eta)->(xi plus or minus n_j,eta plus or minus m_j).

The total event rate is a0 c_sigma |eta|^sigma, with the remainder
assigned to killing. The probability of a genuine shift at any event
is at most epsilon/a0<1. Thus the process has finitely many genuine
shifts almost surely, as proved in CFU. Odd n_j are unnecessary:
alternating signs can be retained in the payoff instead of absorbed
by a fixed spatial translation.

## FWL2. A bounded phase correction pays the transport degeneracy

For xi!=0 put q_x=|xi|^p, y=eta/q_x, and define

    Phi(xi,eta)=R(xi,eta)^kappa
                    exp[-delta arctan(sgn(xi)y)].           (FWL2.1)

At xi=0 set Phi(0,eta)=|eta|^kappa, including Phi(0,0)=0.
The phase factor is bounded above and below, so

    exp(-pi delta/2)R^kappa<=Phi
                               <=exp(pi delta/2)R^kappa. (FWL2.2)

The function need not be continuous when xi crosses zero. This
causes no drift defect: xi is constant on every continuous segment
of the frequency process, and changes only by jumps. Along each
such segment Phi is locally absolutely continuous in eta; the
cusp at eta=0 is also covered by that ordinary chain rule.

For xi!=0, its drift satisfies, at almost every eta,

    xi partial_eta Phi
       <=q_x^sigma Phi [kappa/(1+|y|)-delta/(1+y^2)].       (FWL2.3)

Indeed differentiating R^kappa gives the first upper bound, while
differentiating arctan(sgn(xi)eta/q_x) gives exactly the negative
second term, because |xi|/q_x=q_x^sigma. In particular this term
is strictly dissipative near eta=0 even when the instantaneous
stable killing rate is small there.

## FWL3. Every shell jump is paid by the same MWP integral

MWP3 proves, for 0<kappa<2-sigma,

    (1/2)sum_j ell_j(eta)[R(theta-beta_j)^kappa
                           +R(theta+beta_j)^kappa]
       <=(1+B_kappa)c_sigma |eta|^sigma R(theta)^kappa,
    B_kappa->0 as kappa decreases to zero.                 (FWL3.1)

Here beta_j=(n_j,m_j(t)), with the current physical time understood.
The ratio of the two bounded phase factors in (FWL2.1) is at most
exp(pi delta), also when one of the spatial frequencies is zero.
Consequently the full killed generator G obeys

    G Phi<=xi partial_eta Phi
         -c_sigma[a0-epsilon exp(pi delta)(1+B_kappa)]
                                              |eta|^sigma Phi. (FWL3.2)

The negative term is the total event rate, not just the killing
rate: writing genuine jump differences and then killing gives
epsilon/2 sum ell_j Phi(receiver)-a0 c_sigma |eta|^sigma Phi.
Thus no outgoing shift term is omitted in (FWL3.2).

Choose delta>0 first so epsilon exp(pi delta)<a0. Then choose
kappa>0 sufficiently small that

    kappa<min(1,sigma,2-sigma),
    c_sigma[a0-epsilon exp(pi delta)(1+B_kappa)]>=c0>0,
    kappa<=delta/4,  kappa<=c0/2,                         (FWL3.3)

for one fixed c0 depending only on the displayed parameters.
For |y|<=1, (FWL2.3)--(FWL3.2) are at most
-delta q_x^sigma Phi/4. For |y|>=1, they are at most
-c0 q_x^sigma |y|^sigma Phi/2. Since
R=q_x(1+|y|), these two regions give

    G Phi<=-c1 R^sigma Phi<=-c2 Phi^(1+sigma/kappa),       (FWL3.4)

with positive structural c1,c2. At xi=0 the drift is zero and the
same conclusion follows directly from (FWL3.2), since R=|eta|.
At the origin all symbols and both sides are zero.

All inequalities are uniform in the number of shells, the current
time, and the reset pattern. No derivative of m_j(t) is used.

## FWL4. An actual dual moment bound uniform in terminal frequency

First take a finite head. Put Phi=0 at the cemetery. The accepted
shift count has a geometric tail, while each finite-head shift
has bounded size on a fixed time interval. Hence every polynomial
frequency moment needed in the localized Dynkin identity is finite.
The deterministic segment chain rule in FWL2 and the jump formula
justify Dynkin's identity even though Phi has the stated cusps.

If U_N(r) is the expectation of Phi after backward elapsed time r,
including zero on killed paths, (FWL3.4) and Jensen's inequality give

    U_N'(r)<=-c2 U_N(r)^(1+sigma/kappa)  for almost every r.

The expectation includes the cemetery, so Jensen uses a probability
measure of total mass one. Integrating this scalar inequality gives

    U_N(r)<=min{Phi(theta_0),
                  [c2(sigma/kappa)r]^(-kappa/sigma)}.     (FWL4.1)

The constants are independent of the finite head and its initial
terminal frequency theta_0.

There is a simple exact passage to the infinite dual. Use its same
event hazard and mark selection, and kill it at its first genuine
shift with index j>N. This is precisely the N-head dual: omitted
shift rates have been added to killing, leaving the total event
rate unchanged. On every infinite-dual path there are only finitely
many accepted shifts. The events that none uses an index above N
increase to the full event of survival to the initial time.
For the nonnegative terminal payoff Phi, monotone convergence
therefore passes (FWL4.1) to the infinite process.

Using (FWL2.2), the result is

    E[R(Theta_r)^kappa; alive at r]
                  <=C min{R(theta_0)^kappa,r^(-kappa/sigma)}. (FWL4.2)

This is a positive-time bound independent of the starting frequency
of the dual. It is stronger than the propagation estimate in MWP.

## FWL5. Uniform smoothing of every terminal Fourier mode

The exact characteristic equation of CFU has the signed dual form

    E_(s,z) exp[-i theta.Z_t]
       =E_theta[(-1)^(N_L) exp[-i Theta_L.z]; alive at L],
    L=t-s,                                               (FWL5.1)

where N_L counts genuine frequency shifts. This follows by expanding
the bounded killed payoff into its interaction words; its terms are
the same Neumann series as CFU2--3. When n_j are odd, the sign can
equivalently be removed by CFU4's fixed position translation.

For two starting points z,z', use

    |exp[-i theta'.z]-exp[-i theta'.z']|
                         <=2[R(theta')d_k(z,z')]^kappa

inside (FWL5.1), and apply (FWL4.2). This gives

    |P_(s,t)e_Theta(z)-P_(s,t)e_Theta(z')|
        <=C min{R(Theta)^kappa,(t-s)^(-kappa/sigma)}
                                                d_k(z,z')^kappa,
    e_Theta(z)=exp[-i Theta.z].                          (FWL5.2)

In particular the positive-time seminorm is uniform over ALL real
terminal Fourier frequencies, not only a fixed finite frequency set.

If phi has a finite Fourier--Stieltjes representation
phi(z)=integral e_Theta(z)nu_phi(dTheta), Fubini now requires only
the UNWEIGHTED total variation of nu_phi and gives

    [P_(s,t)phi]_(C_k^kappa)
       <=C(t-s)^(-kappa/sigma)||nu_phi||_(TV).            (FWL5.3)

One may combine this with MWP's weighted propagation bound near the
terminal time. On positive distance from that time, the Markov and
stable-increment argument in MWP5 also gives Euclidean spacetime
Holder continuity of exponent kappa/(1+sigma), with constants uniform
over all finite heads and all terminal data with bounded Fourier--
Stieltjes norm.

For a bounded inhomogeneity with a measurable Fourier--Stieltjes
representation of uniformly bounded norm, the same Duhamel estimate
integrates (t-s)^(-kappa/sigma).
This is finite because kappa<sigma. Such a source premise is stronger
than the bounded-source premise in the exact repository target.

## FWL6. Exact implications and limitations

The matched ODF kernel cannot produce a counterexample to every
positive Holder exponent merely by letting the terminal datum be
one higher and higher frequency plane wave. The same holds for
terminal trigonometric sums with uniformly bounded sums of absolute
coefficients. This conclusion uses the ACTUAL well-posed law and
is uniform over its finite-shell approximations.

An arbitrary bounded function need not have bounded Fourier--Stieltjes
norm, and the norm in (FWL5.3) is not bounded by its supremum. Thus
the result is not a TV estimate for transition laws. Nor does the
positive dual moment supply the missing bounded-data estimate by
Fourier inversion: summing absolute Fourier coefficients would
insert exactly the additional norm displayed in (FWL5.3).

In particular this is compatible with the dense singular forward
endpoints in ODF. It narrows the classical-counterexample search
inside that explicit cascade to a collective bounded-data effect
whose Fourier--Stieltjes norms grow, or to coefficient geometry
outside the matching used in (MWP3.1). No such construction or
unrestricted Holder proof is given here.

Exact dependencies:

- MWP, `binary_matched_shell_wiener_holder_propagation.md`, blob
  `0cfe7d7a73a10e9d64e348eb2592b9bf08074b0c`, especially MWP3.
- Its independent audit,
  `trace_audit_matched_wiener_propagation.md`, blob
  `1244490d4a425a144477185cfdda252dd9f4b719`.
- CFU, `trace_cosine_shell_fourier_uniqueness.md`, blob
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.

The new Lyapunov inequality, moment comparison and smoothing
consequence are proved in FWL2--5 above.
