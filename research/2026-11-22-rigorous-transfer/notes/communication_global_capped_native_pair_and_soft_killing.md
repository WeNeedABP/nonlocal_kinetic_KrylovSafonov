# A global capped native pair, one conservative control law, and bounded killing

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **GCP35**.
Status: **proved auxiliary construction; independent audit requested**.

The exterior constant cap below preserves the complete upper native source.
The two active sets are disjoint, so one state-dependent residual selector
controls both heights. The resulting balanced law has no source-box or
height killing. If colored populations are subsequently killed at bounded
physical-calendar rates while the base population continues, the exact
three-slot entropy debit is proportional to its small power. This does not
settle the terminal fine-face comparison.

## 1. Exact ancestry and scope

The global-cap/common-selector proposal is due to `/root` in this run.
The native pair is ZBU32, at
`../../2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
exact **13364903477669cc33c67f721b252a011b191c57**, audited at
**8cdb95cbcb92dc3cb72bc585b2434829d8358900**. We use its complete
nonnegative receiving heights, not a contact-only surrogate.

The conservative alternating construction is IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**; the matched-duration BPC35
has exact source **038b9f7952ebe8b1b53e1b37a46bd066b410c758**.

Earlier capping and continued-law arguments are retained as ancestry:

* SFS34, `../../2026-11-20-duality-regularisation/notes/duality_capped_source_freezing_full_tail_action.md`,
  **a9c9753262eb1293720ed86f525a573c889c582e**, uses a rational height cap
  and frozen true-stop histories. It does not supply the exterior constant
  plateau used here.
* HGF27, `../../2026-11-17-morning-continuation/notes/joint_current_homogeneous_binary_fine_faces_without_new_gray_killing.md`,
  **15856c3b104f00bd29926dd7fe3ce26d971e369d**, already continues the common
  law without adding a new gray-state killing measure and obtains vanishing
  unweighted fine faces. We do not claim that principle as new.
* DFG28, `../../2026-11-17-evening-continuation/notes/root_defective_gaussian_fisher_bridge_and_kinetic_clock.md`,
  **6c45f5ef67f64b5b5614a29d4c998a536cff4dde**, retains a singular terminal
  clock. Its displayed binary identity assumes that the uncolored slot is
  the sum of the two colored slots. That assumption changes after the
  colored-only killing below; no current theorem is imported silently.

Fix 0<sigma<2, d>=1 and 0<lambda<=Lambda. Set

    nu(dw)=|w|^(-d-sigma)dw,
    L_k f=(1/2)int delta_w^2 f k(t,x,v,w)nu(dw),
    Y=partial_t+v.grad_x.

Rows are increment-even and lie in [lambda,Lambda]. No source-receiver
symmetry is assumed. At a fixed classical stage let F_0,F_1 be complete
nonnegative receiving fields, with the classical regularity required by
IPB, and suppose on an available source box

    (Y+L_k)F_i<=C,          F_0+F_1>=D,             (G1)

where C>=0. The same original row k is used in the first inequality, and
the second holds wherever the cap can be active. An almost-everywhere
source inequality is enough through its continuous extremal consequence.
The native situation has D>=d_sep/alpha, C structural after the original
fixed-alpha classical approximation, and small own birth heights.

Only the upper source in G1 will be retained. A lower source bound for the
uncapped F_i is not claimed to survive a concave cap.

## 2. The smooth cap and the exterior barrier

Choose once and for all a smooth nonincreasing function rho on [0,infinity)
with 0<=rho<=1, rho=1 on [0,1/2], rho=0 on [1,infinity), and define

    phi(s)=int_0^s rho(u)du,
    c_phi=phi(1) in (1/2,1),
    phi_K(s)=K phi(s/K),       H_K=c_phi K.           (G2)

Thus phi_K is smooth, increasing and concave, equals s for s<=K/2,
and equals the global plateau H_K for s>=K. The active INPUT threshold
K and the plateau VALUE H_K are deliberately distinguished.

Take smooth cutoffs chi_x,chi_v equal to one on the unit balls and zero
outside the balls of radius two, with values in [0,1]. Put

    b_R(x,v)=K[1-chi_x(x/R^(1+sigma))chi_v(v/R)],
    f_i=phi_K(F_i+b_R).                               (G3)

Choose the source box to contain a neighborhood of

    [0,T] x B_(2R^(1+sigma)) x B_(2R).

On the complement of this phase box define f_i=H_K. This agrees with G3
on an open collar: b_R=K there and F_i>=0. Consequently the extension is
classical and globally bounded. All receiving values are literal values
of this extension. The construction never discards a receiving tail.

Uniformly in the source phase,

    |Yb_R|+(Lambda/2)int |delta_w^2 b_R|nu(dw)
                           <=C_cut K R^(-sigma).     (G4)

Indeed, grad_x b_R is supported where |v|<=2R, giving the material
bound K R/R^(1+sigma). In velocity, the second difference is bounded by
C K min(|w|^2/R^2,1), whose stable integral is C K R^(-sigma).

At a point where F_i+b_R<K, the original source is valid. Concavity,
with the COMPLETE paired receiving increments, gives

    (Y+L_k)f_i
       <=phi_K'(F_i+b_R)(Y+L_k)(F_i+b_R)
       <=C+C_cut K R^(-sigma)=:C_cap.                (G5)

At an inactive point F_i+b_R>=K, f_i=H_K, Yf_i=0, and

    L_q f_i<=0                                      (G6)

for EVERY nonnegative even row q, since H_K is the global maximum.
This is also true at the threshold, where all derivatives of the cap
have flattened. An arbitrary constant admissible extension of k outside
the original source box therefore gives a global upper source G5.

For a merely almost-everywhere original equation, apply G5 there and
then use continuity of

    Yf_i+lambda P_i-Lambda N_i,
    P_i=(1/2)int(delta_w^2 f_i)_+nu,
    N_i=(1/2)int(delta_w^2 f_i)_-nu.                  (G7)

The continuous extremal inequality extends to every source point. No
value of a rough original row at an exceptional point is required.

## 3. Disjoint activity and a common full-tail residual selector

Choose 2K<D. Because b_R>=0, both f_i cannot be active at one phase:

    {F_0+b_R<K} intersect {F_1+b_R<K}=empty.          (G8)

At least one f_i equals H_K everywhere, and hence f_0+f_1>=H_K.
On a central birth with b_R=0 and F_i<=K/2, f_i=F_i exactly.

Fix the IPB constants

    0<c<lambda,   0<eta0<lambda-c,   M>Lambda-c,
    eta=min(lambda-c-eta0,M+c-Lambda)>0.

On the fixed compact containing both active sets, choose one finite
library of constant even full-tail rows a_I in [eta0,M] which approximates
the residual minimum for each f_i within e>0. Such a common library is
the union of the two finite libraries in IPB; include the constant row M.
Every action retains its full eta0-stable lower floor and upper tail.

At a phase with one active field f_i, choose the first library row
minimizing L_(a_I)f_i. If neither field is active, use the constant M row.
This is one Borel selector determined by the phase and the TWO fields;
it never consults the immutable color of the starting cohort.

Let I(z) be this selector. For the active field the widened Pucci algebra
gives

    (Y+L_c+L_(a_I(z)))f_i+eta(P_i+N_i)<=C_cap+e.

For the other, inactive field, P_i=0 and

    (Y+L_c+L_(a_I(z)))f_i<=-(c+eta0)N_i.

Consequently BOTH fields obey, with eta'=min(eta,c+eta0)>0,

    (Y+L_c+L_(a_I(z)))f_i+eta'(P_i+N_i)<=C_cap+e.    (G9)

This is a global pointwise source inequality with one common selector.
It includes the full incoming tails at inactive maximum points.

## 4. Conservative balanced law and native limiting order

Run IPB with that common selector, keeping the chosen residual row held
from its physical birth through the following residual piece. Use fresh
independent physical and residual exponential durations of mean h.
There is NO source-box guard and NO height guard. The only terminal
condition is the fixed physical-calendar horizon T. The actual natural
clock still satisfies

    E U_aux<=T+h,         E U<=2T+h.                 (G10)

All coefficients are bounded above and below. There are finitely many
physical births before T, all durations are finite, and all true jumps
are kept. Thus this is a conservative law up to the ordinary terminal
time, including after excursions into the constant plateau region.

At the fixed classical stage, f_i and the finite collection of its held
generators are bounded and uniformly continuous on the whole phase
space: f_i is a constant outside a compact phase set. The IPB splitting
errors and the single terminal incomplete-cycle debit therefore apply
globally. For either starting cohort and either tested field,

    E f_i(Z_T)+(eta'/4)E int_0^U(P_i+N_i)(Z_u)du
       <=E f_i(Z_0)+(C_cap+e)(T+h)+epsilon_h,        (G11)

after harmless structural enlargement of epsilon_h->0. The numerical
reserve eta'/4 is weaker than the IPB reserve and suffices here.
The corresponding absolute material and all-mark native-feature
resources follow from the same IPB negative-drift calculation. G11 is
an assertion about these CAPPED fields; it is not an estimate for the
original unbounded F_i after leaving the central region.

Apply the same proof stopped at any deterministic calendar t<=T. The
same error bound can be chosen uniformly in t. In particular, if the
own births satisfy E f_i(Z_0^i)<=H_0, then

    sup_(0<=t<=T) E f_i(Z_t^i)
                        <=H_0+(C_cap+e)(T+h)+epsilon_h.              (G12)

In the native construction choose, for example,

    K=d_sep/(4alpha),       R so large that K R^(-sigma)<=1.

For each fixed alpha choose the classical stage/source box large enough
to contain the required collar and make its original source error small.
Then choose the library error e and finally h sufficiently small at THAT
fixed stage. Native source boxes are available arbitrarily large; no
uniform-in-stage mesh is asserted (UBM35 forbids that inference).
Subsequently alpha can decrease. Thus C_cap is structural, H_K is of
order alpha^(-1), and the own bounds G12 remain structural. The order
does not require a uniform modulus for the capped classical derivatives.

## 5. A common classifier with controlled conservative error

Define a Borel field X with values in [0,1] by

    X=0 where f_0<H_K,
    X=1 where f_1<H_K,
    X=1/2 where both fields equal H_K.               (G13)

Disjoint activity makes this definition consistent. Pointwise,

    |X-i|<=f_i/H_K,       i=0,1.                    (G14)

Indeed the error is zero on the own active set, and the right side is
one wherever that field is inactive. Hence the conservative law gives

    sup_t sum_i E |X(Z_t^i)-i|<=C/H_K=O(alpha).      (G15)

The field need not be smooth for this classification statement. A smooth
saturated classifier can be used at the cost of replacing the active
threshold by a fixed smaller one; G14 then changes only structurally.
The conclusion is approximate classification, not exact disjoint support
of the two conservative laws.

## 6. Colored-only bounded killing and the exact Euler debit

Keep the common conservative law, including its latent mode and held
row, as the base. For cohort i choose a predictable physical-calendar
hazard 0<=r_i<=r. It operates ONLY during physical motion; there is no
auxiliary-time killing. Give each path the weight

    W_i(t)=exp[-int_0^t r_i(s)ds].                   (G16)

The base paths continue after the associated colored mass is killed.
Let mu_i be the conservative calendar slice, eta_i its W_i-weighted
colored slice, and mu=mu_0+mu_1 the conserved base. Then eta_0+eta_1<=mu
and the colored sink measures satisfy

    0<=kappa_i(dt,dz)<=r eta_i(dt,dz).               (G17)

This domination holds even if the hazard depends on the latent held
row: conditional expectation preserves the upper bound r. After any
common positive linear observation, write

    P=K mu,       a_i=K eta_i,       k_i=K kappa_i,
    0<=k_i<=r a_i.

For 0<p<1/2 define the genuinely THREE-SLOT functional

    E_p=int P^(1-2p) a_0^p a_1^p.                  (G18)

The uncolored slot P has no killing term. Its exact colored-killing
contribution is consequently

    (dE_p)_kill
       =-p int P^(1-2p)a_0^p a_1^p(k_0/a_0+k_1/a_1)
       >=-2pr E_p.                                 (G19)

Use positive regularization or the continuous boundary convention when
a_i=0. The sink is zero there. G19 is an exact algebraic inequality;
it has no singular removal measure and no inverse observation scale.

The distinction between a conserved base and a killed base is essential.
If P were also killed, its derivative would contribute an additional
term weighted by 1-2p. That term need not have a small-power factor.
Likewise, an auxiliary-time hazard need not produce G17 on the collapsed
physical carrier; that case is not asserted here.

## 7. The remaining fine face and current obligations

The conserved base after colored killing is generally NOT a_0+a_1.
Thus DFG28's binary score identity cannot be used verbatim in G18.
A separate three-independent-slot current argument, or an exact retained
latent formulation, is needed to combine G19 with a kinetic entropy clock.

Bounded killing also does not make the terminal colored supports
disjoint. A path may enter a wrong/gray region immediately before the
terminal observation and retain nearly all its weight. G12 alone does
not bound the amount of calendar time it has spent in that region.

For orientation, before any observation the Radon--Nikodym densities
rho_i=d eta_i/d mu satisfy rho_0+rho_1<=1. G15 implies

    int min(rho_0,rho_1)d mu<=C/H_K,
    int (rho_0 rho_1)^p d mu
          <=mu(total)^(1-p)(C/H_K)^p.               (G20)

This is a small, generally NONZERO fine face at fixed alpha. Multiplying
it by a singular terminal clock and then sending the observation width
to zero is not justified. A proposed terminal buffer must prove that the
relevant bad colored mass experiences its hazard for the claimed buffer;
the calendar order cannot be replaced by an unconditional exponential
factor. Neither G19 nor G20 supplies that residence-time statement.

The exact unresolved task is therefore a current-and-fine-face comparison
for the conservative base and the bounded-hazard colored populations.
The unrestricted Holder target is not claimed here.
