# Independent audit of the nonlocal small-power calculation

Date: 2026-11-02. Auditor: /root.
Candidate: current_nonlocal_power_coercivity_probe.md, NPC1--5, blob ae444617dbe0d79e0ed1fcfa982d0d49764d3cb4.
Status: CHECKED; NO_GAP_FOUND in the algebra, finite-band identities and static obstruction. Infinite-band kinetic closure is explicitly excluded.

For y>=x, write r=y/x and d=a-b. Positive growth requires d-b(r-1)>0. Concavity of r^(p-1) for 1<p<=2 bounds its increment by (p-1)(r-1). Completing the square in r-1 gives the constant 1/(4b)<=1/(4k). Interchanging endpoints gives the min(x,y)^p form. Removing k/2 from both coefficients retains the stated coercive term.

Even marks and odd displacement permit the exact factor-1/2 symmetrization of the observed power derivative. Conditional observation preserves the coefficient bounds, so k=lambda-theta is the correct lower coefficient after backward subtraction. Applying the two-point inequality gives NPC3 with p(p-1)/(8k).

For Phi_p=q^2 f^(p-2), its second derivative along an affine (f,q) segment, expressed in (df,dB), is
2 f^p(dB)^2+4(p-1)f^(p-1)B df dB+p(p-1)f^(p-2)B^2(df)^2.
Completing the square leaves 2(2-p)f^p(dB)^2/p. The midpoint Green weight is min(t,1-t)/2. On the selected short interval 0<=t<=1/(2r), the integral lower bound is x^p/54, giving the stated 27p/(2-p) potential constant. Integrated translation invariance produces exactly the difference of the original and two-point averaged potentials.

In the torus calibration, Gaussian convolution multiplies the sine by exp[-(2pi 2^j r)^2/2]; its squared amplitude therefore has the exponential stated in NPC6. At the matching scale the potential drop is independent of j. The half-period two-point average kills that sine. Thus separately bounded monotone potentials with changing mark index cannot be telescoped as if they were one fixed potential.

The calibration has static density and zero instantaneous power derivative. It refutes only that proposed potential summation, not any kinetic occupation bound. The actual infinite Levy measure, physical chronology and scale integration remain unproved beyond the stated finite-band application.
