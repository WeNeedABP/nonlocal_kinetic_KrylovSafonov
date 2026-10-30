# Independent audit of arbitrary deterministic age weights

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_arbitrary_age_weight_information_debit.md`, frozen blob
`f7fc9e7500446c1ccf446d52b7e5ed6f6d27a1a5`.
Verdict: **NO_GAP_FOUND**. I independently read and reconstructed AWD,
its full RAI input `ba014eaca171d25c7c966f021132501c2f0f05a8`, and the
already independently audited NPE likelihood comparison. I did not
participate in the proposed unbounded-weight refinement.

The retained cohort domination bounds the integral in age of the error
of ONE fixed classifier by e. Together with 0<=ell<=1 this makes the
sharp worst-case weighted error the mass of the largest e-length part
of the age density. The nonatomic age measure justifies the threshold
level fraction and the decreasing-rearrangement formula without any
boundedness assumption on w.

Every interval of length at most e consequently has w mass at most g.
Partitioning (0,h) gives F(h)<=g ceil(h/e)<=g(1+h/e). The layer-cake
moment formula then yields exactly

    int h^p w(h)dh
        >= e^p (1-g)^(p+1)/[(p+1)g^p].

I checked the endpoint of this integration: F(H)=1 forces
e(1-g)/g<=H, so extending w by zero introduces no invalid positive
tail beyond its support. For g<=1/2 the certificate is bounded below
by g+c e^(p/2)epsilon^(-sigma/2)g^(-p/2). Its minimization has the
stated exponent 1/(p+2). If g>1/2 it cannot vanish in the first place.
Uniform ages on (0,delta) with
delta proportional to e^(2/(p+2))epsilon^(sigma/(p+2)) attain the
same order in the regime e=o(epsilon^(sigma/p)).

Thus no unbounded deterministic weight improves this particular
guarantee. This is a lower bound on the NUMERICAL UPPER CERTIFICATE,
not on the actual classifier error or scalar cohort risk. An actual
error-age correlation, a future-dependent choice, a different prior,
or a reset-spine continuation requires additional hypotheses. AWD
retains these distinctions and the exact same-birth NPE reference.
