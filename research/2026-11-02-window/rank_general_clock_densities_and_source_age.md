# General clock densities, full pressure path bridges, and exact source-age transfer

Date: 2026-11-02. Author: /root/rank_source.
Status: candidate auxiliary theorem on the EOS replacement law;
independent audit requested. It extends ECI from ordinary time to an
arbitrary intrinsic continuous L2 reference clock. Its pressure bridge
at an off-graph phase is not identified with an ordinary-time bridge.

## GCD1. Two continuous clocks with the same phase measure coincide

Use the EOS selected deterministic-feedback law. Let A and B be
nonnegative continuous adapted increasing clocks, with L2 terminal
values and intrinsic phase-segment increments. For a clock C write

             nu_C(dt,dz)=E[delta_(t,Z_t)dC_t].            (GCD1)

Suppose nu_A=nu_B. By SCF1, inverse-level sampling gives a common
conditional full-future kernel on this phase measure. Put D=A-B.
For any deterministic r the future tail D_r-D_t is an intrinsic
future functional. The same truncation and L2 passage as in ECI give

 E integral_0^r (D_r-D_t)dA_t
             =E integral_0^r (D_r-D_t)dB_t.              (GCD2)

Both clocks are continuous, so the finite-variation square identity
has NO jump-square term:

              E D_r^2=2E integral_0^r(D_r-D_t)dD_t=0.

Rational r and continuity prove A=B indistinguishably. This proof
uses no absolute continuity with respect to ordinary time and no
Borel-right process family. It does require intrinsic future increments
of both clocks, not just their adaptedness or equal mean measures.

## GCD2. A phase Radon--Nikodym derivative is a pathwise clock derivative

More generally suppose nu_B=b nu_A. State-cap at b<=n and set

 B^n=integral 1_(b(t,Z_t)<=n)dB_t,
 C^n=integral b(t,Z_t)1_(b(t,Z_t)<=n)dA_t.              (GCD3)

Both are intrinsic continuous clocks, B^n<=B and C^n<=n A, so both
are L2. Their mean phase measures agree. GCD1 yields B^n=C^n.
Increasing n and discarding the nu_B-null exceptional density set give

                    dB_t=b(t,Z_t)dA_t                 (GCD4)

as indistinguishable random measures. The full B need not be bounded
by a multiple of A pathwise before this argument.

For a continuous signed intrinsic clock C with |dC|<=K dA, apply the
result to K A+C and K A-C. It follows that

         dC_t=c(t,Z_t)dA_t,    |c|<=K,                  (GCD5)

where c=dnu_C/dnu_A. Positive and negative clocks remain within the
same L2/intrinsic scope. ECI is the special reference clock A_t=t.

## GCD3. Every bounded partner path mark factors relative to full pressure

Take A to be the conditional weighted meeting clock, possibly with an
exchange-symmetric deterministic Borel phase-pair restriction. For any
bounded nonnegative functional Phi of the ENTIRE independent partner
path, SCF2 constructs the intrinsic clock A_Phi<=||Phi||A. Thus

                   dA_Phi=c_Phi(t,Z_t)dA_t.             (GCD6)

This is stronger than SCF5's future-only identity. Multiplication by
an arbitrary bounded Borel functional Psi of the ENTIRE first path
is now legitimate, because GCD6 is a pathwise measure identity. It
follows that, under the full marked weighted crossing measure, the
entire partner path is independent of the entire first path given
the first phase endpoint.

For precision, let P^A_(t,z) be the regular conditional first full-path
law under the finite clock measure E[dA_t delta_(t,Z_t,omega)]. This
is a CLOCK bridge. Disintegrating the joint pair measure and using
GCD6 for a countable determining family of Phi yields a product of
P^A_(t,z) with a partner-path kernel. Exchange symmetry gives the
same property at the other endpoint. Therefore the full pair law is

 dLambda(t,x,v,v',omega,omega')
   =dLambda_phase(t,x,v,v')
                   P^A_(t,x,v)(domega)P^A_(t,x,v')(domega'). (GCD7)

The common t,x in this formula are imposed by the meeting. Given the
phase pair, the two ENTIRE paths, including their source histories,
are independent clock bridges. The symmetric normalization 1/2 is
present on both sides and does not alter the conditional probabilities.

The entire paths in GCD7 may include the actual annular thinning
coins and source histories. A bounded PARTNER marked-path functional
is integrated first against the fixed independent marked partner law;
the resulting clock still reads only the FIRST phase segment, so
GCD1--2 apply unchanged. Arbitrary FIRST marked-path labels are
multiplied only AFTER the pathwise clock equality GCD6 is established.
This ordering does not claim that a first history tag itself is an
intrinsic phase-segment functional.

The ordinary regular anchored bridge agrees with the ordinary bridge
by ECI. Off-anchor and singular-pressure bridges in GCD7 remain their
own pressure-clock bridges. No equality between them and an ordinary
dt bridge is asserted.

## GCD4. Signed tagged pressure reduces to a Borel phase difference

For a bounded actual whole-path/history label T_t with the actual
continuity-at-meeting scope, define its clock conditional mean

            b_T(t,x,v)=E_(P^A_(t,x,v))[T_t].             (GCD8)

Then every bounded phase-pair test f satisfies

 integral f (T_t-T'_t)dLambda
      =integral f [b_T(t,x,v)-b_T(t,x,v')]dLambda_phase. (GCD9)

For a fixed nonzero gap cutoff this applies with
f=phi(t,F_t(x))chi(v-v')/(v-v'). Thus the fixed-gap signed tag current
has no unresolved dependence on hidden path history after conditioning
on its PHASE pair. It is a velocity difference quotient of the Borel
clock mean b_T. This does not establish any modulus or Sobolev estimate
for b_T in v, so it does not remove the gap cutoff.

On the regular anchored endpoint v=u(t,x), ECI gives
b_T(t,x,u)=E[T_t|ordinary X_t=x]. The other mean in GCD9 is generally
different and is evaluated at v'!=u. On singular pressure neither
endpoint is assigned an ordinary mean.

## GCD5. Normalize a source-overlap clock and keep the actual source

Suppose a positive intrinsic pressure clock C has

              nu_C=a beta_src

on a retained phase set, where beta_src is the GENUINE postjump
annular source measure from SCF3. On S_n={1/n<=a<=n}, define

 A^n=integral 1_(S_n)(t,Z_t)a(t,Z_t)^(-1)dC_t,
 N^n_t=sum_(tau_j<=t)1_(S_n)(tau_j,Z_(tau_j)).           (GCD10)

Then A^n is continuous intrinsic L2 and nu_(A^n)=beta_src|S_n.
SCF13 identifies it as the continuous reverse compensator of the
actual retained unit source count N^n, with the retained nonzero
jump-square term. Its source selection is a POSTJUMP state test;
no even-mark cancellation for this selection is being asserted.

Let D be any other intrinsic continuous finite-variation receiving
clock whose total variation has a suitable L2 bound. Let k be a
nonnegative age kernel and let psi(t,Z_t) be a deterministic Borel
receiving test. Assume absolute integrability of the following terms.
Define the actual retained past source tag and past clock convolution

 T_k^n(t)=sum_(tau_j<t)1_(S_n)(tau_j,Z_(tau_j))k(t-tau_j),
 A_k^n(t)=integral_(0,t) k(t-s)dA^n_s.                  (GCD11)

Apply SCF13 at the EARLIER time s with the intrinsic future test

           F_s=integral_(s,T] k(t-s)psi(t,Z_t)dD_t.

Fubini, with truncation if needed, gives the exact identity

 E integral_0^T T_k^n(t)psi(t,Z_t)dD_t
        =E integral_0^T A_k^n(t)psi(t,Z_t)dD_t.          (GCD12)

The receiving test can depend on the age parameter h. Unlike a weak
convergence statement against fixed tests, GCD12 needs no h-uniform
continuity of psi. It DOES require its absolute integrability and a
well-defined Borel state test. A distributional entropy derivative
has not thereby been made into a legitimate test.

In particular D can be a fixed-gap signed meeting clock, by GCD5
and its weighted-clock domination. This is an exact source-tag
commutator transfer on the explicitly retained phase-overlap cohort.
It replaces the actual source tag by a past continuous-clock
convolution; it does not set either side to zero.

For example, for ASP's unit exponential-age tag T_h, the ACTUAL source
bridge has conditional postjump mean

             E_src[T_h(t)|t,x,v]=a_h(t,x)+1/h,

on its postjump phase support. The prehistory conditional on x is the
ordinary one, the old velocity is u(t,x), and the true annular mark
w=v-u is independent of that prehistory. The deterministic tag jump
therefore remains exactly 1/h. The pressure-clock bridge mean
b_(T_h)(t,x,v) in GCD8 is not identified with this expression. At a
weighted meeting the actual source label has no jump. Neither SCF's
future comparison nor GCD12 suppresses this difference between the
two past bridges.

## GCD6. Positive self-energy and an actual source estimate

Take D=A^n and psi=1 in GCD12. For bounded nonnegative k,

 E integral T_k^n(t)dA^n_t
       =E integral_(s<t) k(t-s)dA^n_s dA^n_t.           (GCD13)

For a symmetric extension k(|t-s|), the right side is one half of
the full two-time clock energy, because A^n is continuous and has no
diagonal mass. This is a positive identity, not a signed cancellation.

For the cumulative kernel 1_(0,h], A^n<=n C and C is bounded by the
full weighted partner clock when it is a retained pressure clock.
The actual all-source WSC/SCP estimate therefore gives, under its
displayed source/velocity moment localization,

 E integral_(0<t-s<=h) dA^n_s dA^n_t
     =E sum_(tau_j retained) [A^n_(tau_j+h)-A^n_(tau_j)]
     <=C_n h^eta,                                     (GCD14)

with terminal truncation retained and eta the admissible source-clock
power. Consequently

 integral_0^(T-h) E[(A^n_(t+h)-A^n_t)^2]dt
                                  <=2 C_n h^(1+eta). (GCD15)

Indeed a pair of times at separation at most h is contained in a
sliding interval for at most h units of its left endpoint. The same
Abel integration yields O(h^(eta-1)) for the normalized exponential-
age energy. These bounds still fall short of a uniform density bound
or an inverse-gap estimate.

## GCD7. Exact remaining gate

The general continuous-clock uniqueness and full pressure path
factorization are unconditional on the selected EOS law in their
finite-moment scope. The source-age transfer additionally needs an
actual source-overlap phase density and its explicit localization.
Neither theorem proves that all off-anchor pressure is dominated by
the diffuse annular source. Neither supplies velocity regularity of
the pressure-clock tag mean, a small-gap current bound, or a nonlinear
receiving-test chain rule. These are retained as the next obligations.

Dependencies: EOS, ECI, SCF (00307c95ab64e61b39b086b073024c24a77422eb),
AES/WCP, and WSC/SCP only for GCD6's quantitative estimate.
