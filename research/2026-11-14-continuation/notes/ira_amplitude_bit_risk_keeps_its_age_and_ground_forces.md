# IRA amplitude bit risk keeps its age and ground forces

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **IAG**, version 2.
Status: exact frozen-amplitude and physical-kernel comparison identities;
independent audit requested. No native signed-current closure is claimed.

RQB's risk-bounded potential does not evolve by a common conservative
output channel on the actual IRA experiment. The infinite age kernel
has a positive age-bulk defect relative to the stable semigroup, and
output translation moves the terminal weight. The physical velocity
jump instead moves the sender ground and keeps the terminal velocity
fixed. This note records all of these differences in one convention.

## 1. Fix the snapshot, scale, and actual likelihood

Fix a physical time t, a horizon separation tau>0, an immutable-bit
population M_t, and a Gaussian floor epsilon>=0. Include its independent
Gaussian sample Z in the latent variable zeta=(X,V,I,Z). Write mu for
this finite latent measure. Use the SAME native g and terminal k as
RBE, and take the output weight h=1. Let

    W=(F-X-epsilon Z)/tau,       y=W-V,
    z=log(tau_*/tau)>1,
    K_a(y)=int_a^infinity p_b(y) db/b,
    mathsfK_a(zeta,F)=g(V) K_a(y) k(W)/(z tau^d).       (IAG1)

The stable density p_b is normalized so that partial_b p_b=L_0 p_b,
where L_0 is the full symmetric stable generator with its chosen
Levy measure nu. Its exact conjugate on the displayed output is

    L_tau^F f(F)
      =(1/2)int [f(F+tau w)+f(F-tau w)-2f(F)]nu(dw).
                                                               (IAG2)

The common output jump is tau w, NOT w. Its Gamma form is defined
by the usual complete jump product rule.

For Sections 2--4, ONLY a varies. The physical snapshot, tau,z,
epsilon, mu,g,k, and all latent coefficient labels are held fixed.
This is an auxiliary amplitude derivative, evaluated eventually
at a=A tau. It is not the actual time derivative of q or M_t.
All statements may first be read at finite symmetric physical
cutoffs and then with the complete forms at a positive a. The
native smooth positive weights make the kernel and moment actions
integrable on every such fixed prefix; no uniform zero-floor
estimate is being inferred from this local calculation.

## 2. The positive age bulk and the terminal-ground commutator

Define the full positive kernel

    H_a(y)=int_a^infinity p_b(y) db/b^2,
    0<=H_a<=K_a/a.                                   (IAG3)

Integration by parts in b, including the vanishing upper face,
gives the exact identities

    L_0 K_a=-p_a/a+H_a,
    partial_a K_a=L_0 K_a-H_a.                       (IAG4)

Thus the infinite-age kernel is not itself a conservative stable
semigroup kernel in its lower age a.

Let Gamma_0 in the following formula shift W and y by the SAME
w. Put

    mathsfH_a=g(V) k(W) H_a(y)/(z tau^d),
    mathsfE_a=g(V)/(z tau^d)
                  [K_a(y)L_0 k(W)
                         +Gamma_0(K_a(y),k(W))].     (IAG5)

The product rule for the output generator IAG2 now gives

    partial_a mathsfK_a
       =L_tau^F mathsfK_a-mathsfE_a-mathsfH_a.        (IAG6)

Both corrections are part of the actual kernel equation. The
terminal factor k(W) varies under an output translation, even
though it stays fixed under a physical velocity jump at fixed F.
Because W also contains the latent X, k(W) is not a common
function of F which can simply be factored out of all moments.

## 3. The exact forced four-moment bit-risk identity

Fix ONE bounded positive latent coefficient Q(zeta), with
lambda<=Q<=Lambda. It is fixed under this amplitude variation.
Define the actual moment densities

    p=int mathsfK_a dmu,       n=int I mathsfK_a dmu,
    v=int Q mathsfK_a dmu,     w=int IQ mathsfK_a dmu,
    u=n/p,       m=w-u v,      c=m/p.                (IAG7)

Zero-mass conventions are as in RQB; for a nonzero population the
displayed positive kernel gives p>0. Let

    mathsfF_a=-mathsfE_a-mathsfH_a,
    F_p=int mathsfF_a dmu,       F_n=int I mathsfF_a dmu,
    F_v=int Q mathsfF_a dmu,     F_w=int IQ mathsfF_a dmu.

Each moment obeys its exact forced equation

    partial_a p=L_tau^F p+F_p,
    partial_a n=L_tau^F n+F_n,
    partial_a v=L_tau^F v+F_v,
    partial_a w=L_tau^F w+F_w.                       (IAG8)

The same-posterior coefficient-weighted bit risk is

    J_Q=int [(1-2u)w+u^2 v],
    lambda R_I<=J_Q<=Lambda R_I.                     (IAG9)

Write the complete surrogate output-channel reverse current and
its density cross as

    C_Q=2int m L_tau^F u-int v Gamma_tau^F u,
    D_Q=int v Gamma_tau^F u,
    D_cross=int c Gamma_tau^F(p,u).                  (IAG10)

Differentiation of IAG9 using all FOUR equations in IAG8 gives

    partial_a J_Q
       =-2C_Q-D_Q-2D_cross+F_Q,
    F_Q=int [(1-2u)F_w+u^2 F_v
                              -2c(F_n-u F_p)].      (IAG11)

Equivalently, the full forcing is the latent expression

    F_Q=int dmu int dF mathsfF_a(zeta,F)
                [Q(I-u(F))^2-2c(F)(I-u(F))].        (IAG12)

The second term in the bracket is essential: it is the response
of the ORIGINAL posterior to the forced uncolored and colored
moments. A force tested only by Q(I-u)^2 is not the derivative
of this same-posterior potential.

The positive sign of mathsfH_a does not give its contribution to
IAG12 a universal favorable sign. For example, let the conditional
coefficient equal lambda on color zero and Lambda on color one.
For a color-one latent point the bracket is

    (1-u)^2[Lambda-2u(Lambda-lambda)].                (IAG13)

It is negative when Lambda>2lambda and u is sufficiently near
one. The color-zero bracket is then positive. This is a scalar
sign diagnostic, not a claim that the complete integrated age
force is unfavorable in every IRA population or at every contrast.

The convention in Section 1 keeps z fixed. If instead one defines
z(a)=log(A tau_*/a) while varying a, the kernel equation has the
additional scalar force mathsfK_a/[a z(a)]. Its contribution to
IAG11 is exactly J_Q/[a z(a)]: the c(I-u) term integrates to zero
under the SAME original posterior. This normalization face must
be retained in that different amplitude convention.

## 4. The original physical kernel is a different channel

Return to the actual full even parent row q(zeta,w), independent
of the auxiliary bit and Gaussian sample as in the native law.
At one symmetric mark w, define the original physical velocity
action on the likelihood, WITHOUT its parent coefficient, by

    P_w mathsfK_a
       =k(W)/(2z tau^d)
          [g(V+w)K_a(y-w)+g(V-w)K_a(y+w)
                                      -2g(V)K_a(y)]. (IAG14)

Here F,X,Z are fixed during the physical velocity jump. In contrast
the output channel L_(tau w)^F translates every F-dependent factor.
Their exact difference is

    E_w^phys:=P_w mathsfK_a-L_(tau w)^F mathsfK_a

      =1/(2z tau^d) {
          K_a(y-w)[k(W)g(V+w)-g(V)k(W-w)]
         +K_a(y+w)[k(W)g(V-w)-g(V)k(W+w)] } .       (IAG15)

The outgoing terms cancel exactly. Neither incoming term has
been suppressed. This displays the physical sender-ground shift
and the output terminal-ground shift in the SAME scale convention.

Let C_out be the complete reverse Brier current obtained by
integrating the surrogate output channel with its original
parent labels q(zeta,w), and let J_phys be the original physical
current in this frozen observation. The Bayes envelope derivative
tests each colored forward density action by (I-u)^2, so

    J_phys=C_out
       -int nu(dw) int dmu int dF
                      q(zeta,w) E_w^phys (I-u(F))^2. (IAG16)

This identity holds first with symmetric cutoffs. Whenever the
original complete physical current is taken, its same combined
limit must be retained; separated terms are not declared
absolutely integrable at a zero floor by this formula.

For a SINGLE scalar coefficient Q multiplying all marks,
C_out is the C_Q in IAG10. For the actual mark-dependent q_w,
it is the integral of C_(q_w,L_w). The auxiliary derivative in
IAG11 uses the complete L_tau^F and therefore differentiates all
channels for that one Q. RQB's marked-amplitude diagonal remains:
one may not identify the individual L_w derivatives with the
derivative of one shared J_Q or sum infinitely many unweighted
bounded risks. IAG15 does not resolve that separate issue.

## 5. The age force can be paid in a genuinely matched scalar model

The sign diagnostic IAG13 is not an obstruction to every integrated
payment of the age force. A precise positive calibration keeps a
finite UPPER reference age b_*>a and sets g=k=1. Use

    K_(a,b_*)=int_a^(b_*) p_s ds/s,
    U_(a,b_*)=int_a^(b_*) p_s ds/s^2+p_(b_*)/b_*.

The last term is the actual upper-age face. These likelihoods
have finite total mass log(b_*/a), and

    partial_a K_(a,b_*)=L_0K_(a,b_*)-U_(a,b_*),
    L_0K_(a,b_*)=U_(a,b_*)-p_a/a.                   (IAG18)

For one scalar latent coefficient Q and the SAME unweighted output
channel, let B_lower be the actual Q-weighted bit-loss integral
against p_a/a and P_U the corresponding integral against U.
The complete reverse current satisfies exactly

    C_Q=B_lower-P_U,
    C_Q-B_lower=-P_U<=0.                            (IAG19)

This direct identity already pays the age-bulk contribution in
that restricted matched model. Moreover rho=u(1-u)<=|I-u| for
both bit values and |c|<=(Lambda-lambda)rho, so the full forced
test in IAG12 satisfies

    |Q(I-u)^2-2c(I-u)|
       <=C_Q^* Q(I-u)^2,
    C_Q^*=1+2(Lambda-lambda)/lambda.                 (IAG20)

Thus the absolute age force is at most C_Q^*P_U
=C_Q^*(B_lower-C_Q). Inserting this into the forced RQB identity
and moving the resulting current to the left gives, while retaining
the exact density cross,

    C_Q-B_lower
       <=[-(1/2)partial_a J_Q-(1/2)D_Q
                         -D_cross-B_lower]/(1+C_Q^*/2). (IAG21)

No small-contrast assumption is required for this conditional
feedback step. Its ungrounded single-channel hypotheses are
explicit. The finite upper age makes J_Q an actual finite risk;
the full critical K_a without terminal confinement has infinite
total mass on R^d and is not silently assigned a finite J_Q.
All physical stable marks remain present in IAG18--21.

This calibration neither removes mathsfE_a for the actual terminal
weight nor pays the physical sender-ground difference IAG15, the
full-mark diagonal, or the native terminal reaction. It shows why
an indefinite forced test must not be called inherently unpayable.

## 6. The actual characteristic ledger remains unchanged

On the actual trajectory tau=T-t, with a=A tau and the physical
population evolving under its original q, the established RBE
kernel calculation instead gives the complete potential

    ell=(sigma+1)/tau * p_a(y)/K_a(y)
        +L_q^V[g(V)K_a(W-V)]/[g(V)K_a(y)]
        +y.grad log k(W)/tau-1/(tau z).              (IAG17)

The first term is the combined lower-age, Jacobian, and ballistic
dilation face. In this actual characteristic derivative, the
identity div_y(y K_a)=sigma p_a is used directly. Rewriting an
auxiliary amplitude derivative through L_0 as in IAG4 does not
delete or replace any term in IAG17.

In particular partial_a J_Q at FIXED mu,tau,Q cannot be telescoped
as a full tau derivative merely by evaluating it on a=A tau.
Along that trace the actual population, ballistic output map,
normalization, and literal source faces also change. The physical
coefficient label may vary measurably with time and has no assumed
derivative. Its original weak current must be retained; the present
calculation does not introduce a derivative of that label to make
the auxiliary trace into an exact differential.

RKR already estimates the original physical part of this ledger,
with its retained negative forms. An application of IAG11 must
therefore identify its surrogate current, the age and terminal
forces, and IAG15's physical mismatch before claiming a new
payment. The same RKR dissipation cannot also be counted a
second time as independent dissipation for an unmatched output
channel.

The precise remaining task is a signed integrated estimate for
the full corrections in IAG11--16, with the real normalization,
source, and endpoint faces, or a different argument avoiding
those corrections. No derivative of the measurable physical q
was used here, and no such estimate has been proved.

Exact inputs: RQB `cca0809e068ad19cc8c37c98636bd783d3a1f98a`;
DSF v2 `00d40e38cb1534fef2fff3cb541ab753c6ab2b76`;
RBE `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`;
RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`.

Provenance: /root requested an exact test of the row-weighted bit
potential on the ACTUAL IRA kernel, with its common-scale output
translation and physical ground retained. This author derived
IAG4--16. Root independently reconstructed the forced functional,
supplied the simple high-contrast sign witness IAG13, and identified
the matched scalar age-force payment. This author retained its
finite upper-age face in IAG18--21; /root/repo_setup independently
pointed out the direct nonpositive identity in IAG19. The
statement is an exact interface, not a new no-go theorem for
signed native-current methods or a resolution of the target.
