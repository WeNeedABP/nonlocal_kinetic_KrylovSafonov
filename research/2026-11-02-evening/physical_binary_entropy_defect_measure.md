# A positive full-phase binary entropy defect without pointwise receiver traces

Date: 2 November 2026. Author: `/root/physical_response`.
Status: complete auxiliary candidate; independent audit requested.
This is a consequence of the common evolution provided by EPM. It does not
prove positive kinetic communication or identify an ordinary outgoing
posterior carré-du-champ density.

Dependency: `physical_exact_profile_extreme_selection.md`, EPM1--9, frozen
candidate `2fd20078ff6731c29ad0317dff66f41bcafe94cc`. EPM has received a separate
worker audit; the root audit is pending at this writing. All statements below
may alternatively be read under their explicit actual common-Markov-law
hypotheses, independently of the selection construction.

## BEM1. Setting and exact conclusion

Let `Z=(X,V)` be one actual conservative kinetic law on `[0,T]`, with
`X'=V`, even deterministic Borel feedback row `k(t,z,w)` satisfying the
original full stable bounds, and no extra velocity drift or Brownian part.
Let `I in {0,1}` be initially measurable. Assume the ENTIRE future phase is
conditionally independent of the past, including `I`, given current phase
at every deterministic time. Let

    mu_t=Law(Z_t),     b_t(z)=E[I|Z_t=z],
    q_t=b_t mu_t,      n_t=b_t^2 mu_t,
    H(t)=int b_t^2 dmu_t,
    L=H(0)-H(T)>=0.

Assume the structural maximal beta-moment bound from EPM2 for some beta>0.
No density of `mu_t`, regularity of `b_t`, or receiver trace of `b_t` is
assumed. The actual generator on a smooth phase test is

    A_t phi(z)=v.grad_x phi(z)
       +(1/2)int delta_w^2 phi(z) k(t,z,w)nu(dw).

There is a UNIQUE nonnegative finite Radon measure `D` on
`[0,T] x R^(2d)` such that, for every smooth test `phi(t,z)` compactly
supported in phase and C1 in time,

    n_T(phi_T)-n_0(phi_0)
      =int_0^T n_t(partial_t phi+A_t phi)dt - int phi dD.  (BEM1.1)

Its total mass is EXACTLY

    D([0,T] x phase)=L.                                 (BEM1.2)

The endpoint convention in (BEM1.1) retains the ACTUAL state posteriors
at time zero and time T. Any entropy loss concentrated at an endpoint is
included in `D`; it is not dropped by replacing a state value with a
one-sided temporal germ. On the open time interval, this says
`partial_t n=A_t^* n-D` in distributions.

The posterior risk measure `r_t=q_t-n_t=b_t(1-b_t)mu_t` therefore obeys

    r_T(phi_T)-r_0(phi_0)
      =int_0^T r_t(partial_t phi+A_t phi)dt + int phi dD.  (BEM1.3)

The row in these equations is the FULL original selected row. Nothing is
truncated to a finite testing annulus.

## BEM2. Discrete transition Jensen defects

The common evolution gives, for `s<t`,

    E[b_s(Z_s)|Z_t]=b_t(Z_t).

More strongly, with `G_t=sigma(Z_r:t<=r<=T)`,
`B_t=b_t(Z_t)=E[I|G_t]`. Thus for `s<t`,

    E|B_s-B_t|^2=H(s)-H(t).                              (BEM2.1)

In particular `H` is nonincreasing. This is reverse conditional
orthogonality, not a forward-martingale assertion about `B`.

For a partition `pi={0=t_0<...<t_N=T}`, define a positive measure

    D_j(E)=E[(B_(t_j)-B_(t_(j+1)))^2
                              1_(Z_(t_(j+1)) in E)],
    D_pi(dt,dz)=sum_(j=0)^(N-1) delta_(t_(j+1))(dt)D_j(dz). (BEM2.2)

Let `P_(s,t)` denote an actual conditional phase transition. Conditional
orthogonality at the receiving time gives the EXACT measure identity

    (b_(t_j)^2 mu_(t_j)) P_(t_j,t_(j+1))
               -b_(t_(j+1))^2 mu_(t_(j+1))=D_j.         (BEM2.3)

In particular `D_pi` has total mass `L` for EVERY partition. This formula
uses only genuine finite-time transitions; no off-support value of a Borel
same-time receiver posterior is selected.

## BEM3. Quantitative passage of the actual generator term

Let `s_pi(t)` be the left endpoint of the partition interval containing t.
The martingale problem, multiplied by the bounded `F_(t_j)`-measurable
variable `B_(t_j)^2`, and (BEM2.3) give

    n_T(phi_T)-n_0(phi_0)
      =E int_0^T B_(s_pi(t))^2
            [partial_t phi+A_t phi](t,Z_t)dt -int phi dD_pi. (BEM3.1)

This formula has BOTH actual endpoint faces and the original Borel row.
Its generator test is bounded by a constant depending on the smooth test
and the structural row bounds, not on coefficient derivatives.

The left-time posterior replacement is quantitatively paid. Since
`0<=B<=1`, (BEM2.1) and Cauchy--Schwarz give

    int_0^T E|B_(s_pi(t))^2-B_t^2|dt
      <=2 sqrt(T int_0^T [H(s_pi(t))-H(t)]dt)
      <=2 sqrt(T |pi| L).                               (BEM3.2)

For the last bound, on one partition interval its integral is at most
the interval length times `H(t_j)-H(t_(j+1))`, and the losses telescope.
Thus the first term in (BEM3.1) converges to the generator term in
(BEM1.1), even though the row and the posterior are only Borel. The
possible discontinuities of `H` do not need to be removed; (BEM3.2)
already accounts for them.

## BEM4. Tightness of the positive defect, including physical tails

Put `Q_pi=sum_j (B_(t_j)-B_(t_(j+1)))^2`. Then `E Q_pi=L` and

    E Q_pi^2 <=10 L.                                     (BEM4.1)

Here is an elementary proof of the second bound. Reverse the partition
order. The sequence `Y_i=B_(t_(N-i))` is a bounded martingale in the
increasing future sigma-fields. Put `M_i=Y_i-Y_0`, so `|M_i|<=1` and
`M_0=0`. The discrete square identity is

    Q_pi=M_N^2-2 sum_i M_(i-1)(M_i-M_(i-1)).

The martingale transform on the right has squared expectation at most
`E Q_pi=L`. Since `M_N^4<=M_N^2` and `E M_N^2=L`, squaring with
`(a-b)^2<=2a^2+2b^2` proves `E Q_pi^2<=2L+8L=10L`.

For every phase radius R,

    D_pi([0,T] x {|z|>R})
       <=E[Q_pi 1_(sup_t|Z_t|>R)]
       <=sqrt(10 L) P(sup_t|Z_t|>R)^(1/2).               (BEM4.2)

The structural maximal moment estimate makes this uniformly small as R
increases, independently of the partition. Hence the finite positive
measures `D_pi` are tight. Any sequence with mesh tending to zero has a
weakly convergent subsequence on the closed time strip, with no lost mass.

Let `D` be such a limit. Equation (BEM3.2) passes (BEM3.1) to (BEM1.1);
mass preservation in (BEM2.2) and tightness give (BEM1.2). The right side
of (BEM1.1), apart from `D`, is fixed by the actual law. Smooth tensor tests
determine finite Radon measures on the closed time strip. Therefore the
limit is unique, and every vanishing-mesh partition sequence converges to
that same measure.

## BEM5. Labeled equation and risk source

The initial-label weighted law `q_t` satisfies the SAME forward equation
as `mu_t`: multiply every original smooth martingale identity by `I` and
use the deterministic Borel feedback row. Its expectation is

    q_T(phi_T)-q_0(phi_0)
       =int_0^T q_t(partial_t phi+A_t phi)dt.

Subtracting (BEM1.1) gives (BEM1.3). The risk `r` is nonnegative, while
`D` is its nonnegative information-loss source. This is a measure identity,
not an assumption of a classical equation for `b` or of a phase density.

For the EPM/MRP sharp-profile family,

    r_t(phase)=E[(I-b_t(Z_t))^2]
       <=E[(I-clip U(t,Z_t))^2] <= C alpha.

Since `q_t(phase)=E I` is constant, `L=r_T(phase)-r_0(phase)<=C alpha`.
Thus the exact positive entropy defect has total mass `O(alpha)`.
This estimate keeps the original lower stable floor and arbitrary radial
coefficient complexity. It does not yet prove that the defect must have
a positive structural lower bound for the two opposite populations.

## BEM6. What the measure does not identify

The construction deliberately avoids declaring

    D(dt,dz') = int mu_t(dz) K(t,z,dz')
                          [b_t(z')-b_t(z)]^2 dt

with arbitrary ordinary Borel representatives. That formula requires a
canonical same-time receiver trace and a justified instantaneous limit.
`D` includes all actual reverse-information losses and any limiting
continuous or time-face contribution. No decomposition into physical jump
bands is asserted by this note.

Likewise a Duhamel representation using a transition kernel on the entire
support of `D` would require a legal born-path realization of that source;
EPM's actual-time kernels cannot simply be assigned at an unsupported
phase point. The weak identities above need no such assignment.

The next executable use is to convolve (BEM1.1) and (BEM1.3) with the SAME
positive kinetic observation used by FPR, retaining its exact transport
commutator. The remaining challenge is a structural lower payment from
the stable floor and the two-anchor geometry, rather than another formal
same-time posterior chain rule.

