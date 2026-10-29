# Fixed geometric phase copying still pays original energy for every decoder

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new consequence of SSL, PTD and the saved rank theorem;
independent audit requested. It removes ACE's adaptively growing gap
premise for the sufficiently large FIXED geometric base considered here.

Exact sources read and used:

* SSL, `trace_sparse_spatial_spectrum_l2_occupation.md`,
  `2ce2af72ccc25d52b785d25f0bb48de3905348af`.
* PTD, `trace_phase_tag_dense_spatial_foci.md`,
  `704b0db4d7aa88587ca787530eeca2bac9567e0b`.
* ACE, `trace_actual_phase_copy_energy_obstruction.md`, corrected blob
  `884f2dc41b136f3baef6179e12e8d6b933d66782`, ACE2--3 only:
  the exact original-annulus receiver and Bayes-energy inequality.
* RLD, `../2026-10-28-continuation/rank_local_density_exclusion.md`,
  `b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`, RLD1--4.
* TFS, `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
  `4485189182ba4780faeb435e6d169f94bf32ab90`, TFS1--3.

RLD and TFS are imported at their precise actual predictable-law
hypotheses. This note reads their full supporting arguments and
checks the interfaces; it does not supply a new independent audit
of every upstream OJS, RCD, and measurability result they cite.

## GCE1. Fixed parameters and genuine initial products

Fix sigma,lambda,Lambda, two real anchors x_0,x_1, one compactly
supported receiving velocity probability nu_0, and a horizon T.
Let P(I=i)=1/2 and

    Law((X_0,V_0) | I=i)=delta_(x_i) times nu_0.

Use PTD's opposite raw cosine coefficients with

    n_j=B^j, M_j=B^(j/(1+sigma)),
    a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/4.

Choose one FIXED odd B large enough for both PTD's all-phase bias
comparison and SSL5.4. Its value is independent of any later alpha,
head size, starting population, or choice of prescribed focal times.
The phase-carrier gluing gives ONE Borel kernel khat carrying the
two actual tagged laws Q_0,Q_1. The phase bit is immutable in
occupation, and opposite spatial carriers occur at all prescribed
focal times, exactly at PTD's scope.

Let J be any positive-length compact interval in (0,T). Then

    m_J=int_J int_R min(rho_0(t,x),rho_1(t,x)) dx dt>0. (GCE1.1)

This is overlap of REAL spatial occupations, with physical time
retained. It is not inferred from torus projection or from endpoint
weak convergence.

## GCE2. Why the positive overlap follows

SSL gives rho_i in L2(J times R), uniformly from each initial anchor.
Suppose GCE1.1 were false. Choose measurable density versions. Since
both densities are nonnegative, zero integral of their minimum means
their supports are disjoint up to time-space null sets. The fair
mixture therefore has a Borel classifier chi(t,x) such that

    I=chi(t,X_t)                  dt times P-a.e. on int(J).

TFS1--3 apply separately to each conditional tag law: its conservative
actual velocity compensator is increment-even and lies between the
same stable lower and upper bounds. Thus both tagged spatial laws
have full support at every deterministic positive time. The entire
mixture is also an actual predictable stable law. After PTD gluing it
even has one common state-dependent coefficient, although RLD does
not require that additional property.

The spatial L2 densities meet RLD1 on every compact spacetime
rectangle inside int(J) times R. Its transport assumption X'=V,
continuous X, cadlag V, and stable compensator hypotheses also hold.
RLD then forbids the displayed spatial classifier, a contradiction.
This proves GCE1.1.

The reasoning is qualitative. No numerical lower bound on m_J is
claimed. For this one fixed law, its strict positivity is enough to
obstruct a sequence with energy tending to zero.

## GCE3. The exact original receiver gives the energy floor

Choose one finite R so the total source velocity mass of both tags
outside |v|<=R/4 over J is at most m_J/4. This is possible uniformly
for all finite heads and the infinite law by the common stable
positive-moment estimate and the compact initial velocity law.

For the infinite law the restricted spatial overlap m_R is at least
3m_J/4. Use ACE's original annulus receiver

    r_R(w)=(1/(4R))1_([-3R,-R] union [R,3R]),
    gamma_R=4 lambda 3^(-1-sigma)R^(-sigma),
    gamma_R r_R(w)<=khat(t,z,w)|w|^(-1-sigma).

For ANY Borel f:J times R^2 ->[0,1], let E_pre and E_jump be the
actual tagged source error and original jump energy defined in ACE3.
The receiver-density/Bayes calculation there gives

    E_jump(f)>=gamma_R[3m_R/32-E_pre(f)].               (GCE3.1)

Thus no sequence of such fields can have both E_pre=O(alpha) and
E_jump=O(alpha) as alpha decreases to zero. This includes every
possible correlated decoder, arbitrary Fourier complexity, and any
classical field, if it is accurate on these fixed actual tagged laws.
There is no Riesz-product approximation premise.

## GCE4. Uniformity through the actual finite heads

SSL6 gives strong REAL L1 convergence of each branch's finite-head
spatial occupation to its infinite occupation on J. The common
initial law for each branch is fixed and has the uniform moment
needed for the tail passage. Since the minimum is Lipschitz in the
sum norm,

    m_(J,N)=int_J int min(rho_(0,N),rho_(1,N)) ->m_J.

For all sufficiently large N, m_(J,N)>=m_J/2. With the same fixed R
chosen above, their restricted overlaps satisfy m_(R,N)>=m_J/4.
The same original annulus channel is dominated by each finite-head
coefficient. Therefore, for every common field f_N,

    E_jump,N(f_N)>=gamma_R[3m_J/128-E_pre,N(f_N)]       (GCE4.1)

for all sufficiently large N. Here the energy on each branch uses
its actual finite-head kernel before the fair average is taken.
The two finite-head raw kernels are different; the common-state
gluing assertion belongs to the infinite laws. This distinction
does not affect the channel lower bound or Bayes argument.

Consequently a nearbinary family along the actual finite heads also
has a uniform positive energy floor. No passage of a varying field
through a weak receiver trace is assumed; the strong spatial
occupation convergence and the uniform finite receiver comparison
pay that issue directly.

## GCE5. What is now excluded

The fixed sufficiently large geometric cosine cascade really can
retain a phase label and make it spatially visible at dense selected
times. Its full word structure nevertheless forces L2 spatial
occupation. Rank rigidity then yields real spatial overlap, and
one original annulus charges every decoder a positive energy debt.
It cannot realize the original solution-selected small-energy
spatial tag merely by changing from independent/product digits to
an arbitrarily correlated readout.

The conclusion is specific to SSL's sparse spatial-frequency class
and the chosen sufficiently large base. Kernels with a dense spatial
spectrum in each radial band, moderate interacting frequency ratios,
or a non-cosine copying mechanism are not covered. The unrestricted
Holder problem remains unresolved.
