# The multiplicative flag pays the future addition in the logarithmic current recursion

Date: 2026-11-02. Author: /root/signed_current.
Status: new signed whole-source Doob-to-coarse current inequality; independent
audit requested. This removes the former O(1/ell) future-defect face from
that UPPER comparison. It does not remove FPR's fine physical young-age debt.

## MCL1. The same positive source and all physical age cohorts

Use MCG's actual weights G=2^(N_A), b=Delta G=G_- and source S. Set
H=log(1/h), ell=h^theta for fixed 0<theta<1, and
l in J=[3ell/2,2ell] with the small-scale conditions of TLH1. At current
s let

    p_l(s)=E[sum_(r<=s)b_r k_h(s-r+l)delta_(Z_s)],
    q(s)=theta n_[ell](s).

The physical old measure is m=E[G_s delta_(Z_s)]. The same common
Student/rational and future Gaussian observations are used for every
population, with all observation parameters fixed during derivatives.

The positive kernel comparisons used in ASI/TLH are unchanged: they
are pathwise comparisons of coefficients of these same births. In
particular

 0<=q-p_l<=C p_l,
 mass(q-p_l)<=C/H,
 q-p_l<=C m/(H ell),
 D_l=-partial_l p_l>=0, mass(D_l)<=C/(H ell).        (MCL1)

For the mass estimates, the unbounded scalar source rate is not
silently treated as bounded: E[lambda G_s]=lambda exp(lambda s)
is uniformly bounded on the fixed horizon, also under the retained
future-clock convention. Its exact future value is a multiple of G.
The latent caps a n_a<=m remain pathwise. These facts supply every
mass and cap input to TLH. Receiving domination S_obs<=C_R m_obs,
old/new postweight moderation, and the required weighted moments
were verified in MCG1. Thus TLH's signed past/coarse proof applies
to this source, with its unchanged binary chronology and death order.

## MCL2. The actual future pair has only scalar coefficients

Compensation and E[G_(s+u)|H_s,C]=exp(lambda u)G_s give

    mD=a_l m,       nD=p_l+c_l m,
    a_l=exp(lambda l),
    c_l=lambda integral_0^l k_h(l-u)exp(lambda u)du. (MCL2)

Here c_l<=lambda exp(lambda T), uniformly in h,l. In the scale of
MCL1, c_l=lambda(1-theta)+O(ell+1/H). It has order-one mass; no
small-future-mass assertion is needed. The future clock is independent
of these physical-past-derived priors, so its Gaussian-response identity
is exact and its bare Palm term is zero.

Put A_l=a_l+c_l>=1. For any positive m,p and fixed a>=1,c>=0,A=a+c,
the following identity is elementary and exact:

 F_psi(a m,p+c m)
   =F_psi(A m,p)+log(A/a)mass(p)+a psi(c/a)mass(m). (MCL3)

Indeed both sides have the same coefficient of log(A m+p); the
remaining terms are the displayed linear masses. Define

    Phi_A(r)=psi(r)-A psi(r/A),
    Phi_A(0)=Phi_A'(0)=0,
    Phi_A''(r)=(A-1)/[(1+r)(A+r)]>=0.              (MCL4)

Then 0<=Phi_A(r)<=r log A and 0<=Phi_A'(r)<=log A. Inserting MCL4
in MCL3 shows that the future addition is exactly a bounded-curvature
convex entropy deficit, up to linear masses:

    FD=Fp-H_PhiA+log(A_l/a_l)mass(p_l)
                                   +a_l psi(c_l/a_l)mass(m). (MCL5)

Because A_l is uniformly bounded above, all its coefficient bounds
are independent of h. Since linear masses have zero relative current
and zero common observation loss, for EITHER current convention and
for EVERY common observation channel,

    PD=Pp-P_PhiA,
    LD=Lp-L_PhiA.                                  (MCL6)

In particular the terminal heat correction LD-Lp is nonpositive.

## MCL3. The deficit's full physical current costs only the past rate

At FIXED l the actual numerator p_l has physical source k_h(l)S and
death D_l. Its old measure has source S. Thus the exact Phi_A weight
term is

 B_PhiA=k_h(l)integral S Phi_A'(p_l/m)
      -integral D_l Phi_A'(p_l/m)
      +integral S[Phi_A(p_l/m)-(p_l/m)Phi_A'(p_l/m)]. (MCL7)

The three terms have absolute spacetime bounds C_R[k_h(l)+mass(D_l)+1],
using bounded Phi_A', Phi_A<=C r, S<=C_Rm and the bounded masses.
No log(k_h(l)) is introduced. The rational derivative proof for the
state operator uses

 r Phi_A''(r)+r^2|Phi_A'''(r)|<=C_A,

and gives an O_R(1) state budget, uniformly in spatial observation.
The physical-time entropy faces are bounded by C mass(p_l)<=C.
Consequently the exact full-current balance yields

    |integral P_PhiA,physical(s,s+l)ds|
                    <=C_R[1+k_h(l)]
                    <=C_R[1+1/(H ell)].            (MCL8)

The same assertion with a bounded smooth physical-time test includes
its derivative times the bounded entropy, or the corresponding actual
endpoint faces. The coefficient A_l is CONSTANT in this physical-time
derivative; no unrecorded lag derivative has been discarded.

For the Student component,

 PD_Student-Pp_Student
    =-P_PhiA,physical-Lt_PhiA+Lv_PhiA.              (MCL9)

The tilted loss is nonnegative and has a favorable negative sign.
The vertical loss costs O_R(1) by the fixed-v score and finite first-q
moment. Therefore at each fixed l in J,

 integral chi(s)[PD_Student-Pp_Student]ds
                         <=C_R[1+1/(H ell)]        (MCL10)

for nonnegative smooth chi, with its physical-time faces retained.
No normalized lag derivative of an arbitrary O(1) future entropy
defect is needed. The former C/ell estimate is avoided by using the
actual scalar flag formula and the past population's true source rate.

## MCL4. A stronger actual Doob/coarse signed recursion

Combine MCL10 with TLH16 for the SAME weighted source, observation
and normalized nonnegative lag weight supported on J. The result is

 integral_J weight(l) integral_I chi(s) PD_[h](s,s+l)ds dl
   <=theta integral_J weight(l) integral_I chi(s)
                         P_physical,[ell](s,s+l)ds dl
                +C_R[1+(1+log H)/(H ell)].          (MCL11)

All P here are the Student/rational components specified in TLH5.
The full physical current has its corresponding exact heat correction.
This is a strict coefficient theta on the coarse current, but it is
an upper bound for the ACTUAL TERMINAL-DOOB fine-age current. It is
not an upper bound for the fine PHYSICAL current at current s.

The entropy value relation remains

    FD_[h]=theta F_physical,[ell]+O(1)

at the same observation. The mixed age death cannot be replaced by
FD/h or by any other scalar multiple. This matters when attempting
to use MCL11 in an entropy recursion.

## MCL5. What is left after the improvement

FPR9--11 still display the exact difference between the fine physical
population n_[h](s) and its actual past part p_l(s). Its young-age
expression contains the fine mixed death, the fine receiving source,
and the physical/lag entropy faces, or equivalently the opposite
tilted heat difference. None is paid by MCL10.

Also the coarse current in MCL11 uses the SAME lag and observation
as the fine Doob pair. Iterating it at a new larger coarse lag would
require a separate observation/current comparison. A full-Gram
estimate at a positive lag does not supply the fixed-h, arbitrarily
fine observation premise of FSC. These are the remaining obligations;
the future addition itself no longer contributes the former O(1/ell)
upper comparison debt in this auxiliary-weight family.
