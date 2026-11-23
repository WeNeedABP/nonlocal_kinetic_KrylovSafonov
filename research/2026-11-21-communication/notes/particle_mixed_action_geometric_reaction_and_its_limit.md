# MAG36 — Native separation gives a costate reaction, with a precise geometric limit

21 November 2026 UTC. Author: `/root/height_particles`.
**Conditional finite-contact consequence of MLA36 and SAC36.**

The common active height and the two native plateaus retain a positive
action/costate reaction. This note quantifies that reaction before
replacing the individual contacts by a single value. It also gives an
explicit finite-contact geometry showing why these geometric inputs
alone do not force a nonintegrable reaction at the native logarithmic
height scale. The example is not a native PDE or particle-law example.

## 1. Two actual active contacts and the retained costates

Use the complete finite-stage hypotheses and order of limits of MLA36,
with 1<sigma<2, beta=sigma/(sigma-1), fixed gamma>0, fixed mixing
weights omega_0=1-r_0 and omega_1=r_0, and r_*=min(omega_0,omega_1)>0.
Replace its action age by a=theta(T-t), 0<theta<1, as in SAC36.
All statements below concern a fixed positive-age band before the
declared native limits. They do not assert a new limiting envelope.

Take one active original contact b_i of each strict plateau i. Set

    q_i=C_a(b_i-z),
    R_i=log(1+epsilon F_i),
    E_i=R_i+q_i,
    E=omega_0 E_0+omega_1 E_1,
    qbar=omega_0 q_0+omega_1 q_1,
    xi_i=grad_x C_a(b_i-z),
    eta_i=grad_v C_a(b_i-z).                         (G1)

The scalar label costate is denoted ell_* here to distinguish it from
the vertical action costates eta_i. MLA gives

    ell_*=E_0-E_1,
    |ell_*|<=E/r_*,
    R_0+R_1<=(E-qbar)/r_*.                           (G2)

The actual weighted maximum at both contacts has the SAME active
U=exp(E+|ell_*|). Its full receiving calculation and native birth
payment are precisely those of MLA; no additional receiver matching
is assumed here.

Apply SAC's absorption separately to the two MLA contact inequalities
and only then average. This yields positive structural constants with

    D^+E+c_1 sum_i omega_i |eta_i|^sigma
         +c_2 sum_i omega_i |eta_i-a xi_i|^sigma
         +c_3 qbar/a
       <=epsilon A+C_*/a+delta_j.                   (G3)

The finite-cutoff error delta_j tends to zero in MLA's stated order.
This supplies SAC's conditional finite-face interface without a
common-gradient assumption. Constants depend on the fixed p, gamma,
theta and mixing weights; no limit gamma->0 or theta->1 is taken.

## 2. Uniform convexity of the directed action

Write

    S_a(X,V)=(a^(1+1/sigma)X,a^(1/sigma)V),
    kappa_gamma=gamma^(-1/(sigma-1)),
    C_a(d)=kappa_gamma C_1^1(S_a^(-1)d).              (G4)

The unit-action C_1^1 is uniformly convex with power beta:

    [C_1^1(D_0)+C_1^1(D_1)]/2
       -C_1^1((D_0+D_1)/2)>=c|D_0-D_1|^beta.        (G5)

Here is a direct proof, avoiding an inference from norm equivalence.
Let u_i be the minimizing controls for the two endpoint constraints.
Their midpoint is admissible for the midpoint endpoint. Uniform
convexity of |u|^beta, with beta>2, gives a midpoint cost deficit at
least c integral_0^1 |u_0-u_1|^beta. The endpoint map
u -> (integral s u, -integral u) is bounded from L^beta to the finite
dimensional endpoint space, so that integral is at least
c|D_0-D_1|^beta. Taking the midpoint competitor proves G5.

Taking one-sided derivatives in G5 gives

    (grad C_1^1(D_0)-grad C_1^1(D_1)).(D_0-D_1)
                      >=c|D_0-D_1|^beta.

By Cauchy--Schwarz and sigma(beta-1)=beta,

    |grad C_1^1(D_0)-grad C_1^1(D_1)|^sigma
                      >=c|D_0-D_1|^beta.             (G6)

Consequently, with Delta b=b_0-b_1,

    |eta_0-eta_1|^sigma+a^sigma|xi_0-xi_1|^sigma
       >=c kappa_gamma^sigma a^(-1)
                                      |S_a^(-1)Delta b|^beta. (G7)

Also coercivity and the triangle inequality give

    qbar>=c r_* kappa_gamma |S_a^(-1)Delta b|^beta.  (G8)

The sum of the two positive costate expressions in G3 controls the
left side of G7, by the triangle inequality and the positive mixing
weights. Thus the original contact estimate retains the separation
of the two individual costates, not just their average.

Where the two own-label value branches E_i are differentiable and
ordinary envelope differentiation applies to their active contacts,
grad E_i=(-xi_i,-eta_i). Therefore G7 is equivalently a lower bound
on |grad_v ell_*|^sigma+a^sigma|grad_x ell_*|^sigma. This is a
conditional derivative interpretation of the exact contact estimate;
it does not impose differentiability or uniqueness of all contacts.

## 3. The native geometric reaction

Use the saved native same-time pair separation in its precise compact
scope, with constants c_N,C_N>0:

    d_0(b_0,b_1)
      :=|v_0-v_1|+|x_0-x_1|^(1/(1+sigma))
       >=c_N exp[-C_N(1+F_0+F_1)].                   (G9)

Any vanishing finite-stage barrier errors are removed in the same
fixed-band order as in MLA. Since R_i>=0,

    F_0+F_1
       <=epsilon^(-1)[exp(R_0+R_1)-1]
       <=epsilon^(-1)[exp((E-qbar)/r_*)-1].          (G10)

Define

    Psi(s)=min(s^beta,s^(beta(1+sigma))),
    s(E,qbar,a)=c_N a^(-1/sigma)
       exp{-C_N[1+epsilon^(-1)
                           (exp((E-qbar)/r_*)-1)]}.  (G11)

For D=S_a^(-1)Delta b, G9 says

    |D_v|+|D_x|^(1/(1+sigma))>=s(E,qbar,a).

The elementary comparison
|D|+|D|^(1/(1+sigma))>=s implies
|D|^beta>=c Psi(s), separately for s<=1 and s>=1.
Thus both G7 and G8 retain the exact lower reactions

    qbar>=c Psi(s(E,qbar,a)),
    |Delta eta|^sigma+a^sigma|Delta xi|^sigma
                              >=(c/a)Psi(s(E,qbar,a)).         (G12)

The fixed gamma factors have been absorbed into c. One may replace
qbar by zero only inside s to obtain the weaker explicit function
of E and a. Keeping qbar there is stronger and retains the height
actually available after paying the action.

Using half of G3's positive terms for G12 yields a genuine reaction
version of the mixed contact inequality:

    D^+E+(c/a)Psi(s(E,0,a))
           <=epsilon A+C_*/a+delta_j.               (G13)

Additional positive action/costate fractions can be left on the left.
In particular very low E forces a large reaction. Solving the
elementary scale comparison reproduces the native lower growth of
order r_* log log(1/a); it does not improve that growth to log(1/a).

## 4. A finite-contact configuration at the native fine scale

The preceding geometric data do NOT force qbar to be bounded below by
a positive constant, or its paid qbar/a energy to have an infinite
age integral. To see this explicitly, fix any kappa>0, one coordinate
unit vector e, and a in (0,e^(-1)). Put z=(0,0) and

    b_0=( a^(1+1/sigma+kappa/beta)e,0),
    b_1=(-a^(1+1/sigma+kappa/beta)e,0),
    F_0=F_1=M_a=D log(1/a),                          (G14)

where D is a fixed sufficiently large positive constant. Declare
these two atoms to have the opposite binary labels. Homogeneity and
the evenness of the action give

    q_0=q_1=c_gamma a^kappa,
    E_0=E_1=log(1+epsilon D log(1/a))+c_gamma a^kappa,
    E=E_0=E_1,      ell_*=0.                         (G15)

Thus the binary constrained problem on this two-point admissible set
has exactly these contacts and the common active U=exp(E). The native
geometric gap G9 is satisfied for all small a once

    2 C_N D > 1/sigma+kappa/[beta(1+sigma)],

with harmless adjustment for c_N and the fixed factor 2 in the spatial
distance. This follows by comparing the powers of a in G9 and G14.

The normalized displacement has size a^(kappa/beta). Since the
action gradient is homogeneous of degree beta-1, the full individual
costate energies obey

    |eta_i|^sigma+|eta_i-a xi_i|^sigma
                         =c_(gamma,i) a^(kappa-1),
    qbar/a=c_gamma a^(kappa-1).                     (G16)

Their age integral near zero is finite for every kappa>0. For kappa>1
they even tend to zero. At the same time E is of order log log(1/a).
The derivative D^+E along a=theta(T-t) is positive of order
1/[a log(1/a)], which remains below the C_*/a allowance in G13.

This is ONLY a family of finite-contact geometric data. It is not
asserted to arise from one common native classical field on a strip,
to satisfy the full original source/birth inequality, or to carry an
actual kinetic law. In particular it does not refute the target or
the possibility that those additional dynamics rule it out. It proves
the narrower exact limitation: common active U, binary plateaus,
the native exponential pair gap, and the action/costate algebra alone
do not force a nonintegrable positive energy at the native fine scale.

## 5. Remaining mathematical input

G3 and G12 are stronger than discarding the individual actions in
MLA. However their geometric reaction can become very small when the
original finite heights are proportional to log(1/a). A closing use
must retain another actual constraint, for example the unspent full
native harmonic birth or a dynamical compatibility of these contacts
across physical times and action ages. Such a constraint is not
supplied by merely observing the common active transformed height.

Exact antecedents:

* MLA36 `particle_mixed_label_action_contact_inequality.md`, blob
  `473e5d2ba9b388dc934bd1b56b87ebc512a14196`; independent audit
  `276f9f6d5ea56f5555994a03bd1940610a4b02b4`.
* SAC36 `direct_slowed_action_two_costate_curvature_payment.md`, blob
  `201cf67caf39c5d166416b43076035b09da1dd00`; independent audit
  `670e81c6dc170e2d22e17f5a5dfe3b04fdafe0c7`.
* LKA36 `particle_log_height_kinetic_action_and_matched_contact_debit.md`,
  blob `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
